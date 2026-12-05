# All in One Place — automatic Office conversion deployment

The browser cannot start Microsoft Word/LibreOffice on a visitor's computer. For automatic DOCX/XLSX/PPTX → PDF conversion, deploy this project as a web application so the conversion engine runs on the server. Visitors then only upload and click **Convert & Download**.

## Docker (recommended)

On a Linux server with Docker + Compose:

```bash
docker compose up -d --build
```

Open `http://YOUR-SERVER:8765/`. The same origin serves the website and `/api/convert`; no batch file is required for visitors. The container includes LibreOffice Writer/Calc/Impress.

## Reverse proxy / HTTPS

Put Nginx, Caddy, Cloudflare Tunnel, or your hosting provider in front of port 8765 and point your domain at it. Keep `/api/convert` on the same origin as the website.

## Windows development

`start-converter-server.bat` remains available for local development, but it is **not part of the visitor workflow**. In production, use a process manager or Docker `restart: unless-stopped` so the server starts automatically after reboot.

## Fidelity

DOCX/XLSX/PPTX → PDF is rendered by LibreOffice on the server. If Microsoft Office automation is available on a Windows server, `converter-server.py` can prefer Word/Excel/PowerPoint for their respective formats.

---

# Releasing the static site (GitHub Pages)

The site is plain static files. `main` is what is live at https://allinoneplace.online (`CNAME` must stay `allinoneplace.online`). All work is done on `staging`.

## Before every release
```bash
tests/run.sh            # link check, smoke test of every URL, tool checks, dashboard, ads consent, accessibility
python3 scripts/build_tools.py && python3 scripts/build_sitemap.py   # only if tool specs or pages changed
git status              # should be clean
```
Preview with `python3 -m http.server 8765 --bind 0.0.0.0` and open `http://<this-machine-ip>:8765`.

## Release
```bash
git checkout main
git merge --no-ff staging -m "Release: redesign"
git push origin main
```
GitHub Pages rebuilds in about a minute. Afterwards open the live site, try a calculator, a tool page, `/dashboard/`, `/sitemap.xml` and `/robots.txt`, then submit the sitemap in Google Search Console.

## Roll back
`baseline-before-redesign` is a tag on the last version before the redesign.
```bash
git checkout main && git revert -m 1 <merge-commit> && git push origin main      # undo the release, keep history
# or, to restore the old site exactly (rewrites history, only if you must):
# git reset --hard baseline-before-redesign && git push --force-with-lease origin main
```

## Settings you control (no code changes elsewhere)
All in `tools-data.js`, block `AOP_CONFIG`:
- `adsenseClient` (set to `ca-pub-4992792502210826`, matching `ads.txt`) / `adSlots`: set to empty to switch ads off; confirm the publisher ID (also update `ads.txt` and the `google-adsense-account` meta tag in `scripts/build_tools.py` and the pages if the ID differs).
- `newsletterAction`: your email provider's form endpoint; the newsletter section stays hidden while empty.
- Affiliate links: `window.AI_AFFILIATE_LINKS` in `site.js`; a "Try this tool" button only appears for links you fill in.

## Not live yet (needs a backend)
Accounts and cross-device sync, premium plans, AI credits, admin dashboard, uptime/DNS/SSL monitoring tools, server-side HTTP status checker.

## Known notes
- Old calculator URLs (`/emi-calculator.html` etc.) are unchanged, so no redirects are required.
- Static hosting cannot send security headers or a Content-Security-Policy; put the domain behind Cloudflare to add them.
- The converter files (`converter-server.py`, `Dockerfile`, `docker-compose.yml`, `.bat`, `CONVERTER_*.md`) are served publicly by Pages because they sit in the site root. They contain no secrets. Moving them requires updating the converter's paths, so it was left for a later change.
