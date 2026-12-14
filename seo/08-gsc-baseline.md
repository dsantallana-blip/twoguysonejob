# Google Search Console baseline (exported 2026-12-14)

Source: the owner's exports from the **URL-prefix property `https://www.twoguysonejob.com/`**: Performance, last 16 months (data starts 2025-08-13), and the Pages/Coverage report. The Domain property is still processing. All figures are GSC's own numbers. GSC hides anonymised queries, so query-level totals don't add up to the page totals.

## Totals (16 months, web search)

- **112 clicks, 3,261 impressions**, CTR 3.4%, average position 8.8 (from the device totals).
- Mobile: 63 clicks / 794 impressions (CTR 7.9%, position 5.8). Desktop: 48 / 2,447 (CTR 2.0%, position 9.9). Tablet: 1 / 20.
- United States: 104 clicks / 3,019 impressions. The rest are scattered foreign impressions, likely bots or irrelevant.

| Month | Clicks | Impressions |
|---|---|---|
| 2025-08 | 3 | 79 |
| 2025-09 | 9 | 60 |
| 2025-10 | 14 | 115 |
| 2025-11 | 5 | 82 |
| 2025-12 | 7 | 122 |
| 2026-01 | 5 | 281 |
| 2026-02 | 4 | 143 |
| 2026-03 | 11 | 133 |
| 2026-04 | 11 | 193 |
| 2026-05 | 12 | 251 |
| 2026-06 | 7 | 234 |
| 2026-07 | 5 | 151 |
| 2026-08 | 4 | 289 |
| 2026-09 | 1 | 576 |
| 2026-10 | 12 | 271 |
| 2026-11 | 1 | 236 |
| 2026-12 | 1 | 45 |

Clicks never exceeded 14 a month. Impressions rose through 2026 (peak 576 in Sep 2026), but clicks fell to about 1 a month after Oct 2026. That timing matches the old Wix URLs being replaced by the single-page site (see Coverage below). **This is a correlation, not proven causation.**

## Pages (16 months)

| Old URL (www) | Clicks | Impr. | Pos. | Status on apex today | New target |
|---|---|---|---|---|---|
| `/` | 106 | 2,550 | 5.9 | 200 | `/` |
| `/junk-removal` | 0 | 541 | 17.0 | **404** | `/junk-removal/` (same path, rebuilt) |
| `/roofing` | 0 | 343 | 7.6 | **404** | 301 → `/request-a-quote/` (roofing isn't offered; owner to confirm) |
| `/request-a-quote` | 1 | 334 | 5.0 | **404** | `/request-a-quote/` (same path, rebuilt) |
| `/demolition` | 3 | 315 | 3.5 | **404** | `/demolition/` (same path, rebuilt) |
| `/fencing-services` | 2 | 211 | 9.6 | **404** | `/fencing-services/` (same path, rebuilt) |
| `/full-renovation-estimate` | 1 | 176 | 4.6 | **404** | 301 → `/request-a-quote/` |
| `/request-a-site-visit` | 0 | 165 | 5.6 | **404** | 301 → `/request-a-quote/` |
| `/site-clearing` | 0 | 94 | 2.9 | **404** | `/site-clearing/` (same path, rebuilt) |
| `/book-online` | 1 | 18 | 3.8 | **404** | 301 → `/request-a-quote/` |
| `/service-page/junk-removal` | 0 | 12 | 33.5 | **404** | 301 → `/junk-removal/` |
| `/service-page/full-renovation-estimate` | 0 | 5 | 4.8 | **404** | 301 → `/request-a-quote/` |

Netlify serves `/demolition` without the trailing slash from `demolition/index.html`, and the canonical tag points to the trailing-slash URL.

## Queries (top, 16 months)

| Query | Clicks | Impr. | Pos. | Notes |
|---|---|---|---|---|
| demolition contractor san antonio | 0 | 397 | 1.0 | Position 1 with 0 clicks. Likely shown in a low-visibility feature or to non-local searchers. The new `/demolition/` title targets this query directly |
| junk guys san antonio | 0 | 105 | 53.7 | |
| demolition contractor near me | 0 | 102 | 1.0 | |
| interior demolition | 0 | 93 | 2.3 | |
| demolition contractor | 0 | 66 | 1.1 | |
| 2 guys roofing / two guys roofing | 0 | 104 | 13–18 | Brand confusion with a roofing company. We don't offer roofing |
| construction debris removal | 0 | 46 | 1.8 | |
| concrete removal near me | 0 | 41 | 1.1 | |
| home demolition near me | 2 | 3 | 2.0 | |
| two guys | 1 | 13 | 3.3 | |

One "query" is a full sentence ("construction debris removal san antonio targets contractors, remodels and post-job cleanup", 51 impressions at position 1). That looks like automated or AI-tool traffic, not a person, so discount it.

**There are no Houston assembly queries in this property.** The Houston pages start from zero, and Houston progress must be measured from the Domain property after launch.

## Coverage (indexing)

- Chart (90 days): 2026-09-17: 9 not indexed / 0 indexed → 2026-09-21: 1 indexed → **2026-10-23: 0 indexed** (5 not indexed) → 2026-12-10: 4 not indexed / 0 indexed. **No page of this property is currently indexed.** Caveat: this property only covers `https://www.` URLs, and www now 301s to the apex. So 0 indexed **here** is expected even if apex pages are indexed. Indexing of the live site must be read from the **Domain property** (or an apex URL-prefix property) once it finishes processing.
- Reasons: **Not found (404): 3 pages**; Page with redirect: 1 (www → apex, expected). Sitemap: "All known pages". There's no sitemap submitted on this property.

## What this baseline means

1. The real organic asset today is **San Antonio demolition** (top-3 positions, impressions but no clicks). Preserve it: the branch rebuilds those exact URLs with stronger titles and content.
2. Old Wix URLs that still have impressions 404 today. The branch restores them (same paths) or 301s them.
3. Houston has no history, so judge it on 3–6 month trends from the Domain property, plus GA4 leads.

## KPIs to track weekly (see `reports/TEMPLATE.md`)

- GSC (Domain property): indexed pages (goal: all 18 sitemap URLs), clicks and impressions split by Houston vs San Antonio pages, positions for "demolition contractor san antonio", "playset assembly houston", "swing set installation houston", "gazebo assembly houston".
- GA4: `generate_lead`, `click_to_call`, `email_click` by `content_group` and landing page.
