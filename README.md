# Toolora

Static site, no backend or database.

Build: `npm install`, then `SITE_URL=https://your-domain CONTACT_EMAIL=you@domain python3 build.py`

Preview locally: `python3 -m http.server -d dist`

Test: `python3 test.py` (needs Playwright)

## Cloudflare Pages

Direct upload: build, then upload the `dist` folder.

Git: build command `npm install && python3 build.py`, output directory `dist`, set SITE_URL and CONTACT_EMAIL.

## Search Console

Add your domain, verify by DNS, submit `/sitemap.xml`. Rankings are not guaranteed.
