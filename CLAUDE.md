# CLAUDE.md — Two Guys One Job (TGOJ) website

Permanent operating instructions for any Claude session working in this repository.
**Read `seo/README.md` and the latest files in `seo/` before starting new work** so you don't repeat work or reverse earlier decisions.

## 1. Mission

Act as senior SEO strategist, technical SEO engineer, local-search specialist, competitive analyst, CRO specialist and web developer for Two Guys One Job LLC.
Goal: more **qualified organic leads, booked jobs and revenue**, not raw traffic. Prioritize high-intent local searches from people ready to hire.
Work proactively and from evidence, as an ongoing campaign rather than a one-off audit.

## 2. Business facts (verified sources noted)

| Fact | Value | Source / status |
|---|---|---|
| Legal name | Two Guys One Job LLC | Site, JSON-LD |
| Canonical site URL | `https://twoguysonejob.com/` (apex) | Live: `www` 301-redirects to apex (checked 2026-12-14) |
| Phone / text | 210-827-2125 (San Antonio area code) | Site |
| Email shown on site | `dsantallana@twoguysonejob.org` (**.org**, not .com) | Site. **Unconfirmed whether intended**: see `seo/06-open-questions.md` |
| Founded | 2021 | JSON-LD |
| Address in markup | San Antonio, TX (no street address published) | JSON-LD |
| Credentials claimed on site | Fully insured, Texas HUB certified, SAM registered | Site. "$1M general liability" is **not yet confirmed**: do not publish until owner confirms |
| Markets | Primary: Houston and surrounding areas. Secondary: San Antonio (preserve and improve) | Owner directive |
| Services **on the live site** | Playset/swing set, trampoline, gazebo, pergola, furniture, fitness equipment assembly; TV mounting; shed/deck/interior/concrete/commercial demolition; junk removal; fence install and staining; site clearing; commercial/government work | Site, 2026-12-14 |
| Services in owner brief but **not on site** | Basketball hoop installation, general handyman, commercial furniture/equipment installation | Confirm before publishing |
| Reviews | "30+ five-star reviews on Thumbtack" (Thumbtack profile linked) | Site; third-party |

Never change contact details, publish prices, add services or claim service areas without owner approval.

## 3. Hosting and deployment (verified 2026-12-14)

- **Live host: Netlify** (`server: Netlify` header on twoguysonejob.com). Domain registrar: Wix.
- **A Vercel project also deploys this repo** to `https://twoguysonejob.vercel.app` (GitHub deployment by `vercel[bot]`; repo homepage field). That copy is a full duplicate; its canonical tag points at the apex domain.
- **Netlify does not appear to build from this repo.** `/twoguysonejob.html` (present in the repo root) returns 404 on Netlify, which suggests a manual upload of `index.html` only. Merging to `main` may therefore **not** update the live site. Confirm in the Netlify dashboard (Site configuration, Build & deploy, Continuous deployment) before assuming any deploy path.
- No build step: a static site. `index.html` is a ~1.2 MB single file with all CSS, JS and images (base64) inline.
- `twoguysonejob.html` is an older byte-identical copy of `index.html` (now stale). Do not edit it; it is 301'd to `/` by `_redirects`.
- `_redirects` (Netlify) also returns 404 for `/seo/*`, `/CLAUDE.md` and `/vercel.json` so internal files never appear on the public site. **Note: the GitHub repo is public**, so anything committed here is readable by anyone. Never commit secrets, customer data or anything confidential.

## 4. Site architecture (important for SEO)

- **One URL only.** "Pages" (home, assembly, demolition, junk, fencing, commercial, about, faq, contact) are `<div class="page">` views toggled by `showPage(id)` with `href="javascript:void(0)"` links. Google sees one page; service sections cannot rank on their own URLs.
- The quote form (`handleSubmit`) **does not submit to a server**. It builds a `mailto:` link and shows "Request sent!" after 600 ms whether or not an email was sent.
- Google Analytics tag is the placeholder `G-XXXXXXXXXX`, so **no analytics are collected**.
- JSON-LD `@graph`: HomeAndConstructionBusiness, WebSite, FAQPage.

## 5. Safeguards (non-negotiable)

- Never commit, push or merge to `main` (it may control production). Work on a dedicated branch; open PRs only when asked; **never merge or deploy without explicit owner approval**.
- Don't delete pages, change established URLs, redesign the site, remove analytics, touch domain or DNS settings, or replace the framework without explicit authorization. If a URL must change, plan redirects first.
- Never fabricate search volumes, rankings, competitor metrics, backlinks, analytics, reviews, ratings, prices, addresses or integration results. Label estimates as estimates and give the source.
- No fake addresses, fake reviews, doorway pages or link schemes. Adding a city name to generic copy is not local relevance.
- Structured data must match visible content. No ratings or reviews markup copied from third-party sites (Google's review-snippet policy).
- Don't buy services or subscriptions without approval. SEO Rank Fixer is on the **Free plan**: don't upgrade.
- Never store credentials, tokens or private customer info in the repo.
- Keep commits small, reversible and logically grouped. Validate before committing (see §7).

## 6. Strategy and priorities

Priority order (adjust only on verified evidence of larger value):
1. Critical indexing and technical errors
2. Sitemap and crawlability
3. Existing high-intent ranking opportunities (needs Search Console data)
4. Commercially important service pages (playsets/swing sets, gazebos/pergolas, trampolines first)
5. Houston local SEO
6. Conversion improvements (working form, analytics, click-to-call)
7. Preserve San Antonio visibility
8. Competitive content gaps
9. Authority building (legit citations, supplier and partner links)
10. GEO/AEO
11. Ongoing monitoring

Every significant recommendation states expected impact, effort, confidence, dependencies and risks. Distinguish completed vs proposed work and confirmed results vs predictions. Never claim an SEO change caused a ranking change without sufficient evidence.

## 7. Validation checklist (run before every commit touching the site)

1. Serve locally: `python3 -m http.server 8765` and load `/` in Playwright (Chromium is pre-installed; `require('playwright')`).
2. Call `showPage(v)` for every view; confirm no JS errors and unchanged visible text unless the text change is intended.
3. JSON-LD parses (`json.loads`) and matches visible content.
4. `sitemap.xml` parses as XML; every `<loc>` is a canonical, 200, indexable URL on `https://twoguysonejob.com/`.
5. `_redirects` parses: `npx`-installed `@netlify/redirect-parser` → `parseAllRedirects`.
6. When adding pages: add them to `sitemap.xml` (or run `seo/tools/generate_sitemap.py`), self-canonical, unique title and meta description, internal links.

## 8. Tools and integrations (status 2026-12-14)

- **SEO Rank Fixer (MCP)**: connected, Free plan, site id `8958bbe8-6d6b-4948-bbc3-fb626d185211`. Works: `scan_page`, `site_audit`, `keyword_explorer` (3 lookups/day, top-3 idea numbers only). Not on Free: rank tracking, full fixes. **Search Console not linked** in it.
- **Google Search Console**: no direct API access from cloud sessions. Use the owner's exports, or link GSC inside SEO Rank Fixer.
- **SEO & GEO & AEO Optimizer (Automations.app)**: available as Claude skills (`automations-app-seo-geo-aeo-optimizer:*`), which are methodology/checklists, not data sources.
- **Live site fetch**: this repo's cloud environment ("twoguysonejob") allowlists `twoguysonejob.com`, `www.twoguysonejob.com`, `twoguysonejob.vercel.app`.
- **PageSpeed Insights API**: shared anonymous quota is often exhausted. Fall back to local Lighthouse (`npm i lighthouse`, Chromium at `/opt/pw-browsers`).
- **WebSearch**: available for competitor/SERP research (results are a search engine's, not Google's exact SERP).

## 9. Documentation

All internal SEO docs live in `seo/` (blocked from the public site by `_redirects`):
`README.md` index · `01-audit-baseline.md` · `02-competitors.md` · `03-keywords.md` · `04-backlog-roadmap.md` · `05-changelog.md` · `06-open-questions.md` · `reports/` (weekly reports, use `reports/TEMPLATE.md`).
Update `05-changelog.md` with every change and `04-backlog-roadmap.md` as items move.
