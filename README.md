# Toolora

Toolora – Free Tools. Less Effort. More Productivity.

Toolora is an all-in-one collection of free online tools designed to make everyday tasks easier. From calculators and text utilities to image tools and productivity tools, Toolora helps users get things done quickly, easily, and without unnecessary complexity.

**Simple. Fast. Free.**

Static site, no backend or database.

Build: `npm install`, then `SITE_URL=https://your-domain CONTACT_EMAIL=you@domain python3 build.py`

Preview locally: `python3 -m http.server -d dist`

Test: `python3 test.py` (needs Playwright)

## GitHub Pages

The `Deploy Toolora to GitHub Pages` workflow builds and publishes the site on pushes to `main`. The project site is available at `https://gaikwadatharv55.github.io/toolora/`.

## Cloudflare Pages

Direct upload: build, then upload the `dist` folder.

Git: build command `npm install && python3 build.py`, output directory `dist`, set SITE_URL and CONTACT_EMAIL.

## Search Console

Add your domain, verify by DNS, submit `/sitemap.xml`. Rankings are not guaranteed.
