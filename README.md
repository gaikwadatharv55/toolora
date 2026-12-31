# Toolora

Toolora – Free Tools. Less Effort. More Productivity.

Toolora is an all-in-one collection of free online tools designed to make everyday tasks easier. From calculators and text utilities to image tools and productivity tools, Toolora helps users get things done quickly, easily, and without unnecessary complexity.

**Simple. Fast. Free.**

Static site, no backend or database.

Build: `npm install`, then `SITE_URL=https://your-domain CONTACT_EMAIL=you@domain python3 build.py`

Preview locally: `python3 -m http.server -d dist`

Test: `python3 test.py` (needs Playwright)

## Cloudflare Pages

The `Deploy Toolora to Cloudflare Pages` workflow builds and publishes the site on pushes to `main` at `https://toolora.pages.dev/`. Add these repository Actions secrets before running it:

- `CLOUDFLARE_API_TOKEN` — a Cloudflare API token with Pages Edit permission.
- `CLOUDFLARE_ACCOUNT_ID` — the Cloudflare account ID containing the `toolora` Pages project.

For manual deployment, run `npm ci`, then `SITE_URL=https://toolora.pages.dev python3 build.py`, and upload `dist` to Cloudflare Pages.

## Search Console

Add your domain, verify by DNS, submit `/sitemap.xml`. Rankings are not guaranteed.
