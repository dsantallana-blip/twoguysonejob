# Implementation history

## 2026-12-14: branch `claude/gifted-faraday-rg9bw7` (not merged, not deployed)

| Commit | Change | Why | Validation |
|---|---|---|---|
| cd885ee | Canonical, og:url, JSON-LD `@id`/`url` → `https://twoguysonejob.com/`; add `sitemap.xml`, `robots.txt`, `og-image.jpg` (from site's own photos), `og:image:alt`, `twitter:image`, `_redirects`, `llms.txt` | Canonical pointed to a redirecting URL; sitemap, robots and og image all 404 | XML parses; local server serves correct content types; Playwright: all 9 views render, same visible text, no JS errors |
| 43e8167 | Remove `aggregateRating` + `review` from JSON-LD | Ratings copied from Thumbtack violate Google review-snippet policy | JSON-LD parses; visible testimonials unchanged |
| 757f892 | `_redirects`: force (`301!`) the duplicate-page redirect | Netlify doesn't apply non-forced rules when a file exists at the path | `@netlify/redirect-parser`: 4 rules, 0 errors |
| (docs) | Add `CLAUDE.md`, `seo/` docs, `seo/tools/generate_sitemap.py` | Continuity across sessions | n/a |

Not changed: page copy, title, description, contact details, form behaviour, analytics tag, `twoguysonejob.html`, `vercel.json`.

## 2026-12-14 (second session): multi-page rebuild on branch `claude/gifted-faraday-rg9bw7` (not merged)

The owner authorized this work: Netlify Git-linked, GA4 ID, Netlify Forms, .org email, $1M GL insurance, multi-page Houston architecture.

| Change | Why | Validation |
|---|---|---|
| Static generator `site-src/build.py` and page sources in `site-src/pages/`. Generated 19 pages (18 in sitemap) | One-URL site couldn't rank for individual services | `build.py --check`: 0 errors |
| Houston hub + 8 service pages (`/houston/...`) | Owner: Houston = assembly/installation | Playwright: 200, 1 h1, no overflow at 390 px |
| San Antonio pages rebuilt **on their old Wix URLs** (`/demolition/`, `/junk-removal/`, `/fencing-services/`, `/site-clearing/`, `/request-a-quote/`) plus `/commercial/`, `/about/`, `/faq/`, `/thank-you/` (noindex) | These URLs have GSC impressions but 404 today | Same |
| `_redirects`: 301s for `/book-online`, `/request-a-site-visit`, `/full-renovation-estimate`, `/service-page/*`, `/roofing`, `/contact`, `/assembly`; 404 for `/site-src/*` | Recover legacy URL equity and hide sources | redirect-parser: 13 rules, 0 errors |
| Images extracted from base64 into `assets/img/*.webp` with width/height. CSS/JS moved to `assets/`. Fonts load non-blocking | Performance (old LCP 7.3 s) | Lighthouse mobile `/houston/playset-assembly/`: Perf 100, A11y 96, BP 100, SEO 100, LCP 1.5 s (local) |
| GA4 `G-1VEKW4QYQM` (gtag only; GTM not added, since it contains only the same tag) plus events: click_to_call, email_click, quote_form_start, generate_lead (2xx only), quote_form_error | Measurement | Playwright with mocked 200/500 POST |
| Netlify Forms quote form with honeypot, required fields, honest success/error messages and phone/email fallback | Old mailto form showed "sent" even when nothing was sent | Same |
| Copy fixes: literal `{PHONE}`/`{EMAIL}` removed; "Upload your job photos" placeholder removed; "Licensed" and "Fully insured" → "$1M general liability"; "Google profile" link → real GBP; © year dynamic; Houston areas limited to ~20 mi of 77063 | Accuracy | Manual review |
| 3 unverified testimonials (Marcus T., Linda R., James V.) **not carried over** | Possibly placeholders; FTC fake-review rule risk | Owner to confirm |
| `llms.txt` rewritten; `seo/tools/generate_sitemap.py` removed (the builder writes the sitemap) | | |
| Docs: CLAUDE.md, `07-houston-local-strategy.md`, `08-gsc-baseline.md`, `09-measurement-plan.md`, `10-vercel-retirement.md` | Continuity | |

Not changed: `twoguysonejob.html` (301'd), `vercel.json`, the GBP, DNS, the Vercel project.

## 2026-12-14 (third round): owner decisions applied to PR #1 (not merged)

| Change | Why | Validation |
|---|---|---|
| Restored testimonials Marcus T. (junk removal), Linda R. (demolition), James V. (commercial), verbatim; all six on /about/ | Owner confirmed genuine | Build OK |
| `/roofing` and `/roofing/*` → custom 404 (was 301 to quote page); new noindex `404.html` with "we don't offer roofing" | Roofing not offered; don't send roofing traffic to unrelated pages | redirect-parser OK; preview check |
| "Certificate of insurance on request" in trust pills, form note, footer and insurance FAQs | Owner approved | Build OK |
| Christmas light installation: seasonal section on `/houston/handyman-services/` + "Seasonal" option in quote form + llms.txt | Owner: keep as seasonal (it was not on the previous site) | Build OK |
| Photo pipeline: `site-src/add_photos.py` (EXIF/GPS strip, 1600 px WebP), `site-src/photos.json`, `{{gallery:TAG\|Heading}}` on 14 service pages (hidden until photos exist); `seo/11-project-photos.md` | Prepare for real Houston photos | Tested with a synthetic image (rotation, GPS removed, address guard); test files removed |
| Meta descriptions: "Free same-day quotes" → "Free quotes, usually same day" (3 pages) | Avoid overclaiming | Build OK |
| Docs: CLAUDE.md, 06, 07 (GBP eligibility + phone recommendation with Google guideline quote), 09 (owner verification), 10 (Vercel regex/308 details) | Continuity | n/a |

## 2026-12-14: PR #1 merged and deployed to production

- Owner approved the merge. PR #1 merged into `main` (merge commit c2a8f30). Netlify deployed it to https://twoguysonejob.com.
- Production checks passed:
  - 18/18 sitemap URLs return 200 with a self-canonical and `index, follow`
  - Playwright sweep: no JS errors, no horizontal overflow at 390 px
  - GA4 `G-1VEKW4QYQM` only
  - Netlify processes the quote form
  - `/sitemap.xml` and `/robots.txt` return 200
  - Legacy URLs 301 to their trailing-slash versions; `/book-online` → `/request-a-quote/`; `/twoguysonejob.html` → `/`
  - `/roofing` returns 404 (custom page); `/seo/`, `/site-src/`, `/CLAUDE.md` and `/vercel.json` return 404
  - `www` and `http` 301 to the https apex
- Not yet done (owner): GSC sitemap submission and indexing requests (below), GA4 key events (from 12-15).
