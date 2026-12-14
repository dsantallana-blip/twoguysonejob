# Prioritized backlog and roadmap

Status key: ✅ done on branch · 🔒 blocked on owner · ⏳ ready · 💡 proposed (needs approval)
Impact = expected effect on qualified leads. Confidence = how sure we are of the effect.

## Backlog

| # | Item | Status | Impact | Effort | Confidence | Dependencies / risk |
|---|---|---|---|---|---|---|
| 1 | Canonical → apex; og/JSON-LD URLs; sitemap.xml; robots.txt; og-image; `_redirects` | ✅ branch | Medium (removes conflicting signals; enables sitemap) | Low | High | Needs deploy (see #2) |
| 2 | **Confirm Netlify deploy path**: link Netlify to this repo (branch `main`, publish dir `.`, no build) or redeploy manually after merge | ✅ owner linked Netlify | Critical: nothing ships otherwise | Low | High | Netlify dashboard access |
| 3 | Resubmit `https://twoguysonejob.com/sitemap.xml` in GSC; remove the old sitemap entry; URL-inspect `/` and request indexing | 🔒 after deploy | Medium | Low | High | #2 |
| 4 | **Fix the quote form**: real submission (Netlify Forms, free tier 100/mo) + honest success state + mailto fallback | ✅ branch (Netlify Forms) | **High**: current form likely loses leads silently | Low-Med | High | Owner approval; Netlify-linked deploy |
| 5 | **Install real GA4** (replace `G-XXXXXXXXXX`) + key events: `tel:` click, form submit, email click | ✅ branch (G-1VEKW4QYQM) | High (measurement) | Low | High | Owner creates GA4 property |
| 6 | Remove third-party review markup | ✅ branch | Low-Med (policy risk removed) | Low | High | none |
| 7 | **Real service URLs** (playset, gazebo/pergola first): multi-page static site; keep `/` and current views working; crawlable `<a href>` nav | ✅ branch (19 pages) | **High**: only way to rank for service terms | Medium | Medium-High | Approval (architecture change, new URLs, no URL removals); owner photos, project details |
| 8 | Move base64 images to `/img/*.webp` with width/height; self-host or async fonts | ✅ branch | Medium (LCP 7.3 s lab → est. well under 3 s) | Low-Med | Medium | Visual QA |
| 9 | Google Business Profile: confirm it exists, categories, service areas (Houston + SA), photos, link to site; fix "Google profile" link on site | 🔒 owner (Houston GBP proposal in 07) | **High** (Map Pack drives most local leads) | Low | High | GBP URL and access |
| 10 | Title/description rewrite led by service + city (e.g. "Playset & Gazebo Assembly, Demolition \| Houston & San Antonio") | ⏳ after GSC baseline | Medium | Low | Medium | Get GSC query data first to avoid losing current queries |
| 11 | Houston NAP: no Houston phone or address. Decide service-area strategy (no fake addresses) | 💡 see 07-houston-local-strategy.md | Medium | n/a | Medium | Business decision |
| 12 | Email domain `.org` vs `.com` consistency in schema, site and citations | ✅ .org confirmed | Low-Med (entity consistency) | Low | Medium | Owner confirmation |
| 13 | Citations: Thumbtack Houston service area, Angi, Yelp, BBB, Nextdoor, Apple Business Connect, Bing Places; consistent NAP | ⏳ owner actions | Medium | Low | Medium | #11, #12 |
| 14 | Review generation: ask every customer for a Google review (link from GBP) | ⏳ owner | High (Map Pack) | Low | High | GBP |
| 15 | Accessibility: colour contrast, label/name mismatch, heading skip | ⏳ | Low | Low | High | Visual QA |
| 16 | Add `logo`, `openingHoursSpecification`, `areaServed` refinement to schema once facts confirmed | ✅ branch (logo, areaServed) | Low | Low | High | Owner facts |
| 17 | Vercel duplicate (`twoguysonejob.vercel.app`): disable the Vercel project or leave it (canonical now points to apex) | 🔒 approval (10-vercel-retirement.md) | Low | Low | Medium | Owner |
| 18 | Content: playset cost/prep guide, Costco/Sam's gazebo assembly guide, anchoring for Texas wind/soil, project case studies | 💡 | Medium | Medium | Medium | #7; real project facts |
| 19 | Authority: manufacturer/retailer installer programs, Houston/SA chambers, HUB directory, local sponsorships | 💡 | Medium | Medium | Medium | Owner |

## Added 2026-12-14

| # | Item | Status | Impact | Effort | Confidence | Dependencies / risk |
|---|---|---|---|---|---|---|
| 20 | Merge PR after deploy-preview review (forms ✅ verified by owner; GA4 events ✅ verified in Realtime; key events pending 12-15) | ✅ merged + deployed 2026-12-14 (key events pending) | Critical | Low | High | Owner |
| 21 | GSC Domain property (⏳ owner, now unblocked): submit sitemap, request indexing of `/`, `/houston/`, `/demolition/` | 🔒 after merge | High | Low | High | #20 |
| 22 | Houston photos → galleries (pipeline ✅ ready: `11-project-photos.md`) | 🔒 owner photos | Medium | Low | High | Owner |
| 23 | Houston GBP creation + citations (07 doc) | 🔒 approval | High | Medium | Medium | Owner approval, verification |
| 24 | Accessibility: colour contrast + label/name mismatch (Lighthouse A11y 96) | ⏳ | Low | Low | High | none |
| 25 | Content: "how to prepare your yard for a playset" and "gazebo kit assembly: what to expect", with real job data | 💡 | Medium | Medium | Medium | Photos/facts |
| 26 | Weekly report from GSC Domain property + GA4 | ⏳ after merge | n/a | Low | High | #21 |

| 27 | Houston phone number on `/houston/*` (if owner approves a separate number) | 🔒 owner | Medium | Low | Medium | GBP decision |
| 28 | `sms:` "Text photos" link with its own GA4 event (mobile CTR 7.9% vs desktop 2%) | 💡 | Medium | Low | Medium | Owner OK on a new event |

## Roadmap

**Days 0–30 (foundation and measurement)**
- Approve and merge branch fixes; establish the Netlify deploy path (#2); resubmit sitemap (#3).
- Working quote form (#4) and GA4 + call/form events (#5).
- GSC baseline export → first weekly report; GBP audit and fix "Google profile" link (#9).
- Image/font performance fix (#8).

**Days 31–60 (Houston service pages)**
- Build `/playset-assembly/` and `/gazebo-pergola-assembly/` with real photos, process, prep checklist, FAQs, Service schema, crawlable nav (#7).
- Title/meta rewrite informed by GSC (#10). Citations cleanup (#13). Review-request routine (#14).

**Days 61–90 (expand and prove)**
- Trampoline, demolition, junk removal pages; Houston and San Antonio hub pages with real local projects.
- First two content pieces (#18). Authority outreach (#19).
- Compare leads (form + calls) vs the day-30 baseline; adjust priorities.
