# Houston local SEO strategy (2026-12-14)

Scope set by the owner: Houston = **assembly and installation only** (Daniel). San Antonio = demolition, excavation/site clearing, junk/debris, fencing, commercial (Frankie). Keep the two strategies separate. Never publish the owner's residential address.

## 1. Service area (marketing boundary, not a guarantee)

About 20 miles around ZIP 77063 (centroid ≈ 29.735, -95.522). Straight-line distances below are approximate (computed from public city/neighbourhood centroids). Drive times are longer.

| Inside ~20 mi (listed on site) | mi | | Outside (on site as "ask first") | mi |
|---|---|---|---|---|
| Sharpstown / Westchase / Briargrove | 2–3 | | Rosenberg | 21 |
| Memorial / Memorial Villages / Tanglewood | 3 | | Fulshear | 23 |
| Galleria / Uptown | 4 | | Humble, Friendswood | 24 |
| Bellaire | 4 | | Spring | 25 |
| Spring Branch, Meyerland | 5 | | Tomball | 26 |
| Alief, West University Place | 6 | | Clear Lake | 29 |
| Energy Corridor, Medical Center | 7–8 | | Kingwood, The Woodlands | 30 |
| Montrose, Missouri City, Stafford, Heights | 8–9 | | League City | 30 |
| Mission Bend, Downtown | 9 | | Baytown | 33 |
| Sugar Land, Jersey Village | 10–11 | | Conroe | 40 |
| Cinco Ranch | 14 | | | |
| Richmond, Pearland, Katy, Pasadena, Cypress | 18–19 | | | |

The old site listed The Woodlands, Conroe, League City and Baytown. They're outside the boundary and were removed from coverage claims.

## 2. Website (done on branch)

- `/houston/` hub with service area, process, FAQs and quote form. Eight service pages (playset/swing set, gazebo/pergola, trampoline, basketball hoop, furniture, fitness, handyman/TV mounting, commercial installation), each with unique content, Service + BreadcrumbList + FAQPage schema, and a Houston `areaServed` limited to cities inside the radius.
- **No city doorway pages.** Only one page per service. Add a suburb page only once there are real projects, photos and reviews from that suburb to make it substantively different.
- Brand mentions are factual ("we assemble kits from…") with a non-affiliation disclaimer. No "authorized"/"certified installer" claims.

## 3. Google Business Profile for Houston

**Eligibility** (Google's guidelines, support.google.com/business/answer/3038177, checked 2026-12-14): a service-area business with "separate service areas and separate staff at each location" is allowed one profile per location. The service area should be within about 2 hours' drive of the base, and a service-area business must hide its address. No virtual offices, mailboxes or co-working addresses that aren't staffed.

TGOJ appears to qualify: Daniel is in Houston and Frankie in San Antonio, with different services, about 200 miles apart. Google decides eligibility at verification, which usually means a video of the business's tools and vehicle, plus proof of operation in Houston.

**Eligibility assessment (2026-12-14):** likely eligible, based on the owner's facts:
- Separate staff: Daniel in Houston, Frankie in San Antonio.
- A separate service area about 200 miles away, with each area within about 2 hours' drive of its base.
- A real place of operation in Houston, hidden as a service-area business.

Google confirms eligibility only at verification. **Risks:** suspension if Google judges the two profiles duplicates (shared phone, identical categories, or the Houston base is a virtual or unstaffed address). Mitigation: distinct phone, distinct services and categories, a real base, and real Houston photos.

**Proposal (needs owner approval; nothing created; San Antonio profile untouched):**

1. Create a second profile "Two Guys One Job", hidden address (Daniel's Houston base, used only for verification), and a service area with about 10–20 of the in-radius cities/ZIPs above.
2. **Categories: verify the exact names in the GBP category picker before choosing.**
   - Primary candidate: the closest available assembly/installation category, e.g. "Handyman" or a furniture-assembly or playground-equipment category if one exists.
   - Secondary candidates: "Furniture assembly", "Gazebo builder", "Playground equipment supplier" (only if it allows installation-only businesses).
   - Do **not** reuse the San Antonio demolition categories.
3. **Phone (recommendation; owner decision pending).** Get a separate local Houston number (713/281/832) that rings Daniel directly.
   - Google's guideline: "Provide a phone number that connects to your individual business location… Use a local phone number instead of a central call center helpline number whenever possible… The phone number must be under the direct control of the business" (support.google.com/business/answer/3038177, checked 2026-12-14).
   - Using the San Antonio 210 number on both profiles makes them look like one business, raising the risk that they're treated as duplicates. It also routes Houston callers to a San Antonio line.
   - Options: a second mobile line or eSIM on Daniel's phone, or a VoIP number the business controls. Avoid call-tracking numbers as the primary number, and premium numbers.
   - If approved, the site would show the Houston number on `/houston/*` pages and the 210 number on San Antonio pages. That's a small change to `build.py`, and the GA4 `click_to_call` `page_path` would then separate the markets.
4. Website link: `https://twoguysonejob.com/houston/` (with UTM `?utm_source=google&utm_medium=organic&utm_campaign=gbp-houston`).
5. Services list, as on the site: playset assembly, swing set installation, gazebo, pergola, trampoline, basketball hoop, furniture, fitness equipment, handyman/TV mounting, commercial installation. No prices unless approved.
6. Photos: only real Houston jobs (geotag not required). Aim for 10+ at launch, then 2–4 a week.
7. Reviews: after every Houston job, send the GBP review link by text. Never incentivise, gate or write reviews.

**San Antonio profile: do not modify without approval.** Suggestion for later: link it to `/demolition/` instead of `/`.

## 4. Citations (consistent name/phone/URL, no fake addresses)

Priority: Apple Business Connect, Bing Places (can import from GBP), Thumbtack (add a Houston service area and assembly categories), Angi, Yelp (service-area business with hidden address), Nextdoor business page, BBB (optional, paid accreditation not required). Use the same business name, phone, `https://twoguysonejob.com/houston/` and description everywhere.

## 5. Authority (legitimate only)

- Retailer and marketplace installer programs (owner to evaluate; no claims until accepted).
- Houston neighbourhood/HOA newsletters and Facebook groups: share real project photos.
- Local sponsorships (youth sports), which earn real links.
- TX HUB directory and SAM profile: make sure the website URL is listed.

## 6. Measurement

Houston = `content_group: houston-assembly` in GA4. GSC page filter `/houston/`. Track `generate_lead` and `click_to_call` by Houston landing page, and GBP Insights (calls, website clicks) once the profile exists. Don't attribute ranking changes to specific edits without evidence.
