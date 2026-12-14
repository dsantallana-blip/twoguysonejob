# Initial audit and baseline: 2026-12-14

Method: repo inspection; live HTTP checks (curl via this repo's cloud environment); SEO Rank Fixer `scan_page` and `site_audit` (its own crawler); local Lighthouse 12 (mobile, simulated throttling) against the live URL; Playwright rendering. Google Search Console data was **not available** to this session (see `06-open-questions.md`).

## 1. Architecture

| Item | Finding |
|---|---|
| Framework | None. Hand-written static single HTML file (`index.html`, 1,256,275 bytes) with inline CSS/JS and 12 base64 images (~1.1 MB of the file) |
| Host | Netlify (headers `server: Netlify`, `x-nf-request-id`). Live HTML is byte-identical to repo `index.html` |
| Second host | Vercel project deploys the same repo to `twoguysonejob.vercel.app` (duplicate copy) |
| Deploy linkage | Netlify likely **not** linked to the repo: `/twoguysonejob.html` 404s on Netlify though it's in the repo root. Netlify's 404 ETag `1779942399` = 2026-05-28 04:26 UTC, ~7 min after the last GitHub push |
| URLs | One indexable URL: `/`. Nine "views" switched by JS `showPage()`; nav links are `javascript:void(0)` (not crawlable) |
| Forms | Quote form opens a `mailto:` link only; no server-side capture; shows success regardless |
| Analytics | GA4 tag present with placeholder ID `G-XXXXXXXXXX`: **no data is collected** |

## 2. Crawl and index checks (live, 2026-12-14)

| URL | Result |
|---|---|
| `https://twoguysonejob.com/` | 200, `text/html` |
| `https://www.twoguysonejob.com/` | 301 → `https://twoguysonejob.com/` ✅ |
| `http://twoguysonejob.com/` | 301 → https (per SEO Rank Fixer) ✅ |
| `/sitemap.xml` | **404** ❌: confirms the reported issue. Root cause: the file never existed; no generator, no build step |
| `/robots.txt` | **404** ❌ (crawlers treat as "allow all"; no Sitemap: line) |
| `/og-image.jpg` | **404** ❌: social previews referenced a missing image |
| `/llms.txt` | 404 |
| Canonical tag | `https://www.twoguysonejob.com`: **points to a URL that redirects** ❌ (conflicting signal) |

GSC note from the owner: an old sitemap submitted 2025-01-24, last read 2025-09-09, "Success" with 0 discovered URLs. That fits a 404/soft-404 or HTML response at that address. Zero discovered URLs does **not** mean the site is unindexed: the homepage can be indexed through links.

## 3. On-page

| Element | Finding | Severity |
|---|---|---|
| Title (78 chars) | "Two Guys One Job LLC \| Assembly, Demolition & More \| Houston & San Antonio, TX": truncated; leads with brand, not service | Medium |
| Meta description (168 chars) | Truncated; lists 5 services | Low |
| H1s | 9 H1s (one per view); home H1 "We build it. We tear it down. You move on." shares no words with title | Low (structural) |
| Heading order | One skip (H1 → H3) in FAQ | Low |
| Images | 10/10 have alt; 2 lack width/height | Low |
| Internal links | Only 1 crawlable internal link; 3 "Learn More →" links to `javascript:void(0)` | **High** (architectural) |
| Broken link | "Google profile" link points to the site itself, not the Google Business Profile | Medium (trust/local) |
| Word count | ~966 words main text on home view; ~8,300 characters across all views | OK |

## 4. Structured data (before changes)

- HomeAndConstructionBusiness, WebSite, FAQPage: all parse, required fields present.
- `@id`/`url` used the redirecting `www` host.
- `aggregateRating` 5.0/30 + 3 `Review` items copied from Thumbtack: violates Google's review-snippet guidelines (no third-party aggregation; self-serving LocalBusiness reviews ineligible). **Removed.**
- Missing recommended: `streetAddress`, `postalCode`, `geo`, `openingHoursSpecification`, `logo`. Do not invent: owner input needed (service-area business may intentionally omit street address).
- FAQPage rich results are restricted by Google to authoritative government/health sites since 2023; markup is still valid and harmless, but **don't expect FAQ rich results**.

## 5. Performance (Lighthouse 12, mobile, live URL)

| Metric | Value |
|---|---|
| Performance score | 59 |
| SEO / Accessibility / Best practices | 92 / 96 / 96 |
| FCP = LCP = Speed Index | 7.3 s (simulated slow 4G) |
| TBT / CLS | 0 ms / 0 |
| Transfer size | 945 KiB (HTML is the bulk) |
| DOM elements | 1,490 |

Main cause: 1.1 MB of base64 images inside the HTML must download before anything renders. Fix: move images to files (`/img/*.webp`) with width/height. Expected LCP improvement is large; no field (CrUX) data exists for the site, so this is lab-only.
Other: render-blocking Google Fonts CSS (~1.85 s est.), colour-contrast failures, label/name mismatch.

## 6. Tool scores (third-party, not Google metrics)

SEO Rank Fixer scan: 65/100 overall (SEO 70, AEO 94, GEO 92). Site audit health 70/100 (3 warnings, 2 pages crawled). All 9 major AI crawlers allowed.

## 7. Search performance baseline

**Not available.** No Search Console access in this session, and GA4 is a placeholder. Baseline to capture once access exists: 16-month GSC clicks, impressions, CTR and position by query and page; indexed pages; queries containing houston / san antonio / assembly terms.

Off-site presence found (WebSearch, 2026-12-14): Thumbtack profile (San Antonio, handyman category), HomeAdvisor/Angi profile "TwoGuysOneJob" (5.0), Yelp URL in JSON-LD (not verified). **No Houston-specific listing found.** No Google Business Profile URL known.

## 8. Strengths to preserve

Fast server (HTML in 0.6 s); HTTPS + HSTS; clean www/http redirects; good alt text; zero CLS/TBT; strong, specific trust content (SAM/HUB, named commercial projects with dollar figures, real before/after photos); FAQ content in plain language; prominent click-to-call; mobile viewport; AI crawlers allowed.
