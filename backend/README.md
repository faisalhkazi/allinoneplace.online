# Enquiry backend (Cloudflare Worker + D1)

Receives enquiries from the website form, stores them, optionally emails you, and serves a protected lead list to `/admin/`.

**Status: written but NOT deployed or tested against live Cloudflare.** Until you deploy it and set `formEndpoint` in `site-content.js`, the website form stays honest: it cannot send, or falls back to opening your email app if you set an email address.

## Deploy (about 20 minutes, free tier is enough)
1. Cloudflare account, then `npm i -g wrangler` and `wrangler login`.
2. `cd backend && cp wrangler.toml.example wrangler.toml`
3. `wrangler d1 create aop-enquiries`, paste the printed `database_id` into `wrangler.toml`.
4. `wrangler d1 execute aop-enquiries --remote --file=schema.sql`
5. Secrets (values are never put in the website code):
   - `wrangler secret put ADMIN_TOKEN`   (a long random string, at least 24 characters; generate with `openssl rand -hex 32`)
   - `wrangler secret put IP_SALT`       (any long random string)
   - Optional spam check: `wrangler secret put TURNSTILE_SECRET`, and put the matching *site key* in `site-content.js` as `turnstileSiteKey`.
   - Optional email alerts: create a Resend account, verify a sender, then `wrangler secret put RESEND_API_KEY` and set `NOTIFY_EMAIL` and `FROM_EMAIL` in `wrangler.toml`.
6. `wrangler deploy`. Note the URL (for example `https://aop-enquiries.<you>.workers.dev`). A custom route such as `api.allinoneplace.online` is nicer.
7. In `site-content.js` set `contact.formEndpoint` to `<worker URL>/api/enquiry`, and set `email` / `whatsapp`. Commit and push.
8. Open `https://allinoneplace.online/admin/`, paste the admin token and check a test enquiry appears. **Send yourself a real test enquiry first.**

## Security notes
- Only requests from `ALLOWED_ORIGIN` are accepted; inputs are length-limited and validated again on the server; SQL uses bound parameters; IPs are stored only as salted hashes; at most 5 enquiries per IP per hour.
- Admin endpoints need `Authorization: Bearer <ADMIN_TOKEN>` and refuse to run if the token is missing or shorter than 24 characters. For stronger protection, also put the admin route behind Cloudflare Access.
- The admin page keeps the token in the browser tab (sessionStorage) only until you close it.
- Enquiries contain personal data. Delete them when no longer needed; the Privacy Policy already says people can ask for deletion.

## Not built yet
Editing service descriptions from the admin page (they live in `site-content.js` for now), user accounts, exports.
