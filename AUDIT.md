# Phase 1 Audit — All in One Place (2026-12-05)

Checkpoint: local git tag `baseline-before-redesign` (= `main`, commit d0c996a). Working branch: `staging`.

## Current stack
- Pure static site: 40 hand-written HTML pages (~6.9k lines), one shared `site.css` (93 KB) and `site.js` (46 KB, injects nav/footer/ads and hosts ~40 in-browser tools).
- No framework, no build step, no database, no auth, no tests, no CI.
- Hosting: GitHub Pages style (`CNAME` = allinoneplace.online). Optional `converter-server.py` + Dockerfile (LibreOffice) for Office→PDF; not used by the live static host.
- URLs are flat (`/emi-calculator.html`), not `/tools/<slug>`.

## What exists (keep)
- Calculators: scientific, percentage, age, BMI, EMI, tip, GST, profit margin, markup, break-even, invoice, 5 loan pages, credit cards.
- Dev/QA/website tools (in `site.js`): JSON formatter/validator, JWT, Base64, UUID, timestamp, regex, HTTP status, meta/robots/sitemap/favicon generators, QR, barcode, URL shortener, test-case/bug-report/test-data/SQL generators, color, HTML formatter.
- Career: resume builder, resume analyzer, JD analyzer, mock interview. Islamic: tasbeeh, zakat, hijri, prayer, qibla, ramadan, quiz, Quran/Hadith/Dua.
- Others: file converter, website builder + 5 downloadable templates, website monitor, videos, education, AI-tools advice, legal pages.

## Gaps vs. the brief
- Missing tools: Date, Discount, Salary, Tax, Business Expense calculators; URL encoder, hash generator, HTML/CSS minify, word counter, JSON compare, XPath helper, HTTP request builder, text summarizer/email/caption AI tools; DNS, SSL, uptime, domain info (need a backend).
- No global search, favorites, recents, dark mode, accounts, dashboard, newsletter, admin, analytics, blog.
- Monetization: no real ads wired (`AD_URLS` are placeholders, no `adsbygoogle` script on any page); affiliate links all empty; no premium/credits.
- Homepage is a card dashboard, not the requested hero + search + sections.

## Defects and risks found
1. **AdSense ID mismatch**: `ads.txt` and page meta use `pub-4992792502210826`; `site.js` has `ca-pub-4992795020210826`. One is wrong; verify against your AdSense account before enabling ads.
2. Sitemap lists 30 URLs for 40 pages; only the homepage has JSON-LD; no breadcrumbs, no per-tool landing pages.
3. HTTP status checker and website monitor run in the browser, so they are CORS-limited and unreliable. They need a server-side function to be honest tools.
4. URL shortener depends on third-party is.gd; QR relies on an external service per README.
5. File converter server binds 127.0.0.1:8765 with no size limit/rate limit review yet; do not expose publicly as-is.
6. Inline-heavy HTML (long one-line scripts) and duplicated head/markup across pages make maintenance and consistency hard.
7. No automated tests; broken-link scan of static hrefs found none (only JS template strings).

## Recommended architecture
Don't replace what works. Keep the site static and fast (good for SEO/Core Web Vitals and free hosting), and migrate in steps:
- **Now (static):** a design system in CSS variables (Apple-inspired tokens from your brief, light/dark), shared component JS, a `tools.json` registry that drives nav, search, categories, sitemap and related tools. Generate `/tools/<slug>/` pages from templates with a small Node build script; add redirects from old `.html` URLs (static redirect stubs with canonical + meta refresh, since Pages has no server redirects).
- **Later (needs backend):** accounts, sync, premium, AI credits, admin, monitoring tools, analytics. Suggested: Cloudflare Workers/Pages Functions + D1 (or Supabase) + Stripe, with secrets kept server-side. This is a decision to make when we reach Phase 6+.

## Monetization approach (realistic)
AdSense slots outside tool controls (needs correct publisher ID and consent banner for EEA/UK), clearly disclosed affiliate cards (only real links you supply), then premium/AI credits once accounts exist. No fabricated numbers or reviews.

## Phase plan
1. Audit (this doc) — done.
2. Design system + components.
3. Homepage + navigation (hero, search, trending/categories/featured/new, newsletter, footer).
4. Rebuild existing tool pages on the new system, verify each works.
5. New high-value client-side tools from the gap list.
6. Search, favorites, recents (localStorage first), then accounts.
7. SEO: `/tools/` URLs, redirects, sitemap, JSON-LD, content.
8. Monetization infrastructure.
9. Admin dashboard (backend required).
10. Security/perf/a11y/testing.
11. Deployment prep.

Each phase is previewed at http://192.168.0.135:8765 on `staging` and only merged to `main` after your approval.

## Decisions needed from you
- Confirm the correct AdSense publisher ID.
- Backend platform preference for Phase 6+ (Cloudflare vs Supabase vs your own server).
- Homepage changes are what you'll see first; OK to start with Phase 2–3?

## Progress log
- Phases 1–3 done: audit, design system (`ds.css`), tools registry (`tools-data.js`), new homepage.
- Phase 4 done: all inner pages on the new header/footer/tokens, placeholder offers and fake plans hidden.
- Phase 5 done (2026-12-05): 11 new browser-only tools at `/tools/<slug>/`, generated by `scripts/build_tools.py` from `scripts/tool_specs.py` (edit the specs, then re-run the script). Added to sitemap and registry.
- Phase 6 (client side) done (2026-12-05): `/dashboard/` (favorites, recently used, recommendations, history, theme preference, JSON export/import), favorite + share buttons on tool pages, homepage "Recommended for you", keyboard shortcuts (`/`, `g d`, `g h`, `t`). All data lives in browser localStorage. Accounts and automatic cross-device sync are NOT built; they need a backend decision.
- Phase 7 (SEO) done (2026-12-05): 19 dedicated `/tools/<slug>/` landing pages for working site.js tools (inline mode via `#tool-host`), breadcrumbs + BreadcrumbList/WebApplication JSON-LD + og:image on every indexable page, shorter titles, regenerated sitemap (69 URLs, `scripts/build_sitemap.py`), robots.txt disallows `/dashboard/`. Existing `.html` URLs were deliberately NOT moved, so no redirects are needed.
- Weak tools found (no dedicated page, need rebuilding): SQL Query Generator (returns SELECT * with two keyword hacks), Test-case Generator (10 fixed generic cases), Business Name Generator, Test Data / Random Test Data (fixed patterns), Resume / JD Analyzer (hard-coded QA keyword list), HTTP Status Checker (CORS-limited), QR and Barcode generators (send your text to third-party services api.qrserver.com / barcode.tec-it.com), Quran/Hadith/Prayer/Qibla (link-outs only).
- Weak tools rebuilt (2026-12-05): QR Code Generator and Barcode Generator now run fully in the browser using vendored MIT libraries in `/vendor` (no third-party requests; see `vendor/LICENSES.md`). New pages: SQL Query Builder (validated identifiers, escaped values, no-WHERE warnings), Test Data Generator (schema, CSV/JSON, seeded repeatable output, replaces Random Test Data), Test Case Generator (positive/negative/boundary/edge cases per field, CSV export), Business Name Generator (built from the user's keywords), Resume & Job Match Analyzer (generic keyword overlap, replaces Resume and Job Description analyzers; the hard-coded QA keyword list is gone). Old `?tool=` deep links forward to the new pages. Specs live in `scripts/tool_specs_rebuilt.py`. Still open: HTTP Status Checker (needs server-side function) and the Quran/Hadith/Prayer/Qibla link-outs.
- Phase 8 (monetization infrastructure) done on the static side (2026-12-05): consent-gated AdSense loader `ads.js`, switched on only when `AOP_CONFIG.adsenseClient` (in `tools-data.js`) holds a valid publisher ID; until then no banner, no Google requests and no ad space is shown. Accept/decline banner, "Ad choices" footer link to change the choice, ad units via `AOP_CONFIG.adSlots`. Legacy ad loader and placeholder boxes in `site.js` disabled (it also held a mismatched publisher ID). AI Tools page: removed the developer "Affiliate setup" panel and the dead "link not added yet" buttons; "Try this tool" buttons appear only when a real affiliate URL is set. NOT built (needs backend and your input): premium plans, AI credits, Stripe checkout, newsletter sending. Needs from you: the correct AdSense publisher ID, ad unit IDs, real affiliate URLs.
- Phase 10 (security / performance / accessibility / testing) done (2026-12-05):
  - Accessibility: automated sweep of all 76 sitemap pages (lang, title, description, single h1, no heading skips, unique ids, alt text, names on buttons/links, labelled fields). Fixed footer headings, hub and loan page heading order, and unlabeled dynamic fields (resume builder, new generators). Now 0 findings. Focus-visible outlines and reduced-motion handling were already in `ds.css`.
  - Performance: removed unused 92 KB `site.css`; pages load only `ds.css` (11 KB) + `ds-pages.css` (16 KB) with deferred scripts; no web fonts on site pages (system font stack).
  - Privacy/security: QR and barcode no longer contact third parties; AdSense loads only after consent; no secrets in frontend; all `target=_blank` links carry `noopener`. Remaining third-party calls: is.gd (URL Shortener, disclosed on the tool), YouTube thumbnails/embeds on Videos, thum.io (website builder/monitor preview), and fonts inside the downloadable templates only.
  - Not done: a Content-Security-Policy (needs HTTP headers; GitHub Pages cannot set them and pages use inline scripts, so do this with Cloudflare headers plus nonces during deployment), HTTP security headers in general, rate limiting (no backend yet).
  - Housekeeping to consider before launch: developer files (`converter-server.py`, `Dockerfile`, `docker-compose.yml`, `*_REPORT.md`, `.bat`) are published on GitHub Pages; consider moving them out of the site root.
  - Tests: `tests/run.sh` runs 7 browser suites (smoke of every URL on desktop and mobile, 36 calculator/tool checks, dashboard, inline tool pages, rebuilt tools, ad consent, accessibility sweep). Setup instructions are at the top of the script.
- Phase 11 (deployment prep) done (2026-12-05): release, rollback and settings guide appended to `DEPLOYMENT.md`, static pre-release check `tests/links.py` (internal links, sitemap, canonicals, JSON-LD, placeholders, CNAME) added to `tests/run.sh`, `.nojekyll` added. `staging` is 10 commits ahead of `main`; nothing has been merged or pushed.
- AdSense enabled on staging (2026-12-05): `AOP_CONFIG.adsenseClient` = ca-pub-4992792502210826 (same ID as ads.txt and 75 page meta tags; the mismatching ID in site.js removed). Consent banner appears once published; ad units appear after AdSense approval and slot IDs are added.
- Trust and freelance leads feature built on staging (2026-12-05): homepage sections (mission "Built to Make Your Digital Life Easier", "Need Something More Specific?" with the 8 services, "Have an Idea? Let's Build It Together." CTA with enquiry modal, founder message), `/hire-me/` landing page (services, problems, skills, selected work, process, enquiry form, FAQ; ProfessionalService/FAQPage/BreadcrumbList JSON-LD), subtle per-category "need something custom?" hint on tool pages, footer "Hire me" link, privacy policy section on enquiries. All text, services, contact details and photo come from `site-content.js`. The form never fakes success: with a `formEndpoint` it shows success only after a 2xx response; with only an email it opens an email draft and says nothing was sent; with neither it is disabled and says so. Spam protection: honeypot, minimum fill time, 30 s client rate limit, optional Cloudflare Turnstile. `backend/` (Cloudflare Worker + D1 schema + README) stores enquiries, enforces server-side validation and an IP rate limit, sends optional Resend email alerts and serves a token-protected lead list to `/admin/` (statuses New/Contacted/In Discussion/Won/Lost, internal notes). The backend is NOT deployed and has only had a syntax check; the admin page was tested against a mocked API. Editing services from the admin page is not built (content lives in `site-content.js`). Nothing invented: no testimonials, years of experience or credentials; portfolio lists only things live on this site.
- Homepage simplified and recolored (2026-12-05): home cut from ~12 sections to hero, popular tools, category image tiles (existing themed backgrounds), on-demand full tool list and one combined mission/custom-solutions band (home height 3927px -> 2756px desktop); founder message moved to /hire-me/, full mission text to /about.html; palette changed from near-black to deep blue text, light blue tints, blue-violet gradient accents and a navy dark mode; light is now the default (dark only via the toggle); logo recolored.
- Navy dark theme is the default again with a light option (2026-12-05): the toggle (moon/sun icon, remembered in the browser) switches to the lighter palette. Popular tools became a compact two-column list (about 245px instead of about 520px); homepage now about 2,520px tall.
- All homepage tool lists (Pick up where you left off, Recommended, Popular, Find the right tool) now use the compact two-column list with a favorite star; Browse by category tiles unchanged (2026-12-05).

## Canva visuals
- 9 category tile illustrations (Canva, user-approved) exported 1920x1080, converted to 960x540 WebP in `assets/tiles/` (20-50 KB each); `ds.js` tiles now use them.
- Social share image ("Free tools. Real value.") saved as `assets/og-share.jpg` (1200x630, 90 KB) and set as og:image/twitter:image on all pages and in `scripts/build_tools.py`. Old `assets/og-default.png` is unused.

## YouTube feature
- `videos-data.js` (edit video list), `watch.js` renderer, homepage band under the hero, red YouTube pill in header, redesigned `/videos.html`. All links open YouTube in a new tab.

## Boxes removed
- Dashboard favorites/recent/recommended and every "Related tools" block now use the compact list; dashboard preferences and history are flat rows.

## Resume builder rebuild
- `resume-engine.js`: 100 templates (12 layouts x 10 palettes x 5 fonts, all unique), HTML render, print-to-PDF (real text), hand-built DOCX (editable, real bullet lists), TXT, and simple content checks. All single column, no tables/images/icons.
- `resume-builder.html`: form + live preview, add/remove entries, saved in the browser, 100-template gallery with sample PDF/Word per template. `tests/resume.py` covers it.
- Canva was not used for the templates (text must stay real for ATS); gallery thumbnails are live renders.

## Quality sweep
- Fixed scientific calculator (multi-digit numbers were read as multiplication; keys unreadable). Legacy colour variables aliased to the theme; dark on-accent; default button/select backgrounds; Education and AI Tools pages follow the theme.
- New tests: contrast.py (77 pages x dark/light/mobile), fuzz.py (53 tool pages), calc.py.

## Teacher Toolkit
- Hub `/teacher-toolkit/`, header pill and homepage band. Everything runs in the browser; student data stays on the device (localStorage, photos in memory only).
- Report Card Maker (`rc-engine.js`) and Student ID Card Maker (`idc-engine.js`) share `school-lib.js` (CSV/XLSX reader, PDF writer, ZIP writer, print). One PDF plus a ZIP of separate PDFs.
- Learning Games: `/learning-games/play/` is a no-login build of the Frolikarsh games (500 games, Class 1 to 10), built from a copy of the private repo (the repo itself was not changed; no signing keys used). Info and teacher-app/student-app instructions at `/tools/learning-games/`. App installers are not on the site: the page asks schools to contact us.
- 14 more tools, generated by `scripts/build_teacher.py` from `scripts/teacher/*.html` and `specs.py`; shared `tt.js` / `tt.css` (class list shared between tools, DOCX writer, logo upload). `tests/teacher.py` exercises each one.
- Tile image: Canva (AI-generated image exported at 1600x900).
- Open: installers for the teacher and student apps (hosting/links); DOCX files not checked in real Word.
