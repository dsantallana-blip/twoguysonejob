# Implementation history

## 2026-12-14: branch `claude/gifted-faraday-rg9bw7` (not merged, not deployed)

| Commit | Change | Why | Validation |
|---|---|---|---|
| cd885ee | Canonical, og:url, JSON-LD `@id`/`url` → `https://twoguysonejob.com/`; add `sitemap.xml`, `robots.txt`, `og-image.jpg` (from site's own photos), `og:image:alt`, `twitter:image`, `_redirects`, `llms.txt` | Canonical pointed to a redirecting URL; sitemap, robots and og image all 404 | XML parses; local server serves correct content types; Playwright: all 9 views render, same visible text, no JS errors |
| 43e8167 | Remove `aggregateRating` + `review` from JSON-LD | Ratings copied from Thumbtack violate Google review-snippet policy | JSON-LD parses; visible testimonials unchanged |
| 757f892 | `_redirects`: force (`301!`) the duplicate-page redirect | Netlify doesn't apply non-forced rules when a file exists at the path | `@netlify/redirect-parser`: 4 rules, 0 errors |
| (docs) | Add `CLAUDE.md`, `seo/` docs, `seo/tools/generate_sitemap.py` | Continuity across sessions | n/a |

Not changed: page copy, title, description, contact details, form behaviour, analytics tag, `twoguysonejob.html`, `vercel.json`.
