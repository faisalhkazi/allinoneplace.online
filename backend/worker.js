// Cloudflare Worker: receives project enquiries from the website and gives you a protected lead list.
// Bindings and secrets (see README.md): DB (D1), ALLOWED_ORIGIN, ADMIN_TOKEN (secret), IP_SALT (secret),
// optional TURNSTILE_SECRET, RESEND_API_KEY, NOTIFY_EMAIL, FROM_EMAIL.
const STATUSES = ['New', 'Contacted', 'In Discussion', 'Won', 'Lost'];
const MAX = { name: 100, email: 160, type: 120, description: 3000, budget: 80, timeline: 80, page: 200, notes: 5000 };

function cors(env, req) {
  const origin = req.headers.get('Origin') || '';
  const ok = origin && origin === env.ALLOWED_ORIGIN;
  return {
    'Access-Control-Allow-Origin': ok ? origin : 'null',
    'Access-Control-Allow-Methods': 'GET,POST,PATCH,OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    'Access-Control-Max-Age': '86400',
    'Vary': 'Origin'
  };
}
function json(env, req, body, status) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: Object.assign({ 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }, cors(env, req)) });
}
function clean(v, max) { return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max); }
function esc(s) { return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); }
async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
}
function safeEqual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i); return r === 0;
}
function isAdmin(env, req) {
  if (!env.ADMIN_TOKEN || env.ADMIN_TOKEN.length < 24) return false;           // refuse to run with a weak or missing token
  const h = req.headers.get('Authorization') || '';
  return h.startsWith('Bearer ') && safeEqual(h.slice(7), env.ADMIN_TOKEN);
}

async function verifyTurnstile(env, token, ip) {
  if (!env.TURNSTILE_SECRET) return true;
  if (!token) return false;
  const body = new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: token, remoteip: ip });
  const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body });
  const d = await r.json().catch(() => ({}));
  return !!d.success;
}

async function notify(env, e) {
  if (!env.RESEND_API_KEY || !env.NOTIFY_EMAIL || !env.FROM_EMAIL) return;       // email is optional; the lead is already saved
  const html = '<h2>New project enquiry</h2><p><b>' + esc(e.name) + '</b> &lt;' + esc(e.email) + '&gt;</p><p><b>Type:</b> ' + esc(e.type) +
    '<br><b>Budget:</b> ' + esc(e.budget || '-') + '<br><b>Timeline:</b> ' + esc(e.timeline || '-') + '</p><pre style="white-space:pre-wrap">' + esc(e.description) + '</pre>';
  await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + env.RESEND_API_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: env.FROM_EMAIL, to: [env.NOTIFY_EMAIL], reply_to: e.email, subject: 'New enquiry: ' + e.type, html })
  });
}

async function handleEnquiry(req, env, ctx) {
  if ((req.headers.get('Origin') || '') !== env.ALLOWED_ORIGIN) return json(env, req, { ok: false, error: 'forbidden' }, 403);
  let d; try { d = await req.json(); } catch (e) { return json(env, req, { ok: false, error: 'invalid json' }, 400); }
  const e = {
    name: clean(d.name, MAX.name), email: clean(d.email, MAX.email), type: clean(d.type, MAX.type), description: clean(d.description, MAX.description),
    budget: clean(d.budget, MAX.budget), timeline: clean(d.timeline, MAX.timeline), page: clean(d.page, MAX.page)
  };
  if (e.name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e.email) || !e.type || e.description.length < 20) return json(env, req, { ok: false, error: 'invalid fields' }, 422);
  const ip = req.headers.get('CF-Connecting-IP') || '';
  if (!(await verifyTurnstile(env, clean(d['cf-turnstile-response'], 2048), ip))) return json(env, req, { ok: false, error: 'spam check failed' }, 403);
  const ipHash = await sha256((env.IP_SALT || '') + ip);                         // IP is never stored in clear
  const recent = await env.DB.prepare("SELECT COUNT(*) AS n FROM enquiries WHERE ip_hash = ? AND created_at > strftime('%Y-%m-%dT%H:%M:%SZ','now','-1 hour')").bind(ipHash).first();
  if (recent && recent.n >= 5) return json(env, req, { ok: false, error: 'too many requests' }, 429);
  await env.DB.prepare('INSERT INTO enquiries (name,email,project_type,description,budget,timeline,source_page,ip_hash) VALUES (?,?,?,?,?,?,?,?)')
    .bind(e.name, e.email, e.type, e.description, e.budget, e.timeline, e.page, ipHash).run();   // throws -> 500, so the site never shows false success
  ctx.waitUntil(notify(env, e).catch(() => {}));
  return json(env, req, { ok: true });
}

async function handleAdmin(req, env, url) {
  if (!isAdmin(env, req)) return json(env, req, { ok: false, error: 'unauthorized' }, 401);
  if (req.method === 'GET' && url.pathname === '/api/admin/enquiries') {
    const st = url.searchParams.get('status');
    const q = STATUSES.includes(st)
      ? env.DB.prepare('SELECT id,created_at,name,email,project_type,description,budget,timeline,source_page,status,notes FROM enquiries WHERE status = ? ORDER BY created_at DESC LIMIT 500').bind(st)
      : env.DB.prepare('SELECT id,created_at,name,email,project_type,description,budget,timeline,source_page,status,notes FROM enquiries ORDER BY created_at DESC LIMIT 500');
    const { results } = await q.all();
    return json(env, req, { ok: true, enquiries: results });
  }
  const m = url.pathname.match(/^\/api\/admin\/enquiries\/(\d+)$/);
  if (req.method === 'PATCH' && m) {
    let d; try { d = await req.json(); } catch (e) { return json(env, req, { ok: false, error: 'invalid json' }, 400); }
    const status = d.status, notes = clean(d.notes, MAX.notes);
    if (!STATUSES.includes(status)) return json(env, req, { ok: false, error: 'invalid status' }, 422);
    await env.DB.prepare('UPDATE enquiries SET status = ?, notes = ? WHERE id = ?').bind(status, notes, Number(m[1])).run();
    return json(env, req, { ok: true });
  }
  return json(env, req, { ok: false, error: 'not found' }, 404);
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(env, req) });
    try {
      if (req.method === 'POST' && url.pathname === '/api/enquiry') return await handleEnquiry(req, env, ctx);
      if (url.pathname.startsWith('/api/admin/')) return await handleAdmin(req, env, url);
      return json(env, req, { ok: false, error: 'not found' }, 404);
    } catch (err) {
      return json(env, req, { ok: false, error: 'server error' }, 500);
    }
  }
};
