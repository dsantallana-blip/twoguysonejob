# Open questions and owner actions

Answered 2026-12-14, second round: the 3 extra testimonials are genuine (restored); roofing not offered (removed, `/roofing` → 404); COI wording approved; Christmas light installation kept as seasonal; no affiliate links; Netlify Forms verified on the preview; GA4 events verified in Realtime.

Answered 2026-12-14, first round (see CLAUDE.md §2–3): Netlify linked to GitHub; GA4 ID; Netlify Forms approved; .org email; GBP URL and categories; $1M GL; services split by city; Houston radius; multi-page approved; Vercel to retire with approval; brands.

## Decisions still needed

| # | Question | Why | Blocks |
|---|---|---|---|
| 1 | **Approve merging PR #1** after reviewing the deploy preview | Merging to `main` deploys production | Everything |
| 2 | Does the handyman service exclude **all** plumbing and electrical work? (The page currently says "We don't do licensed trade work" and lists no plumbing or electrical.) | Accuracy | Copy |
| 3 | Approve creating the **Houston GBP** (`07-houston-local-strategy.md`) | Map Pack in Houston | Local SEO |
| 4 | Get a **separate Houston phone number**? (Recommended; see `07`) | GBP guideline and duplicate risk | GBP, citations |
| 5 | Approve the **Vercel redirect** (`10-vercel-retirement.md`, option B) | Duplicate site | Cleanup |
| 6 | Which **Netlify plan** (credit-based or legacy Starter), and its form allowance? | Form limits / site pausing | Forms |
| 7 | Send **Houston project photos** + `captions.csv` (`11-project-photos.md`) | Trust, conversions, GBP | Galleries |
| 8 | **Christmas light installation:** Houston, San Antonio or both? Do you also take lights down? (The site currently says only "available as a seasonal service" on the Houston handyman page.) | Accuracy | Copy |
| 9 | Where were the Marcus T., Linda R. and James V. reviews left (Google, Thumbtack, other)? Optional: lets us link the source | Credibility | none |

## Owner actions

1. **GA4 (from 2026-12-15):** Admin → Events → mark `generate_lead` and `click_to_call` as key events (counting: once per event; no default value). Do not mark `form_submit`. Don't create duplicate events or triggers.
2. **After merge and deploy:**
   - Check the live site.
   - Submit `https://twoguysonejob.com/sitemap.xml` in the GSC **Domain** property.
   - Request indexing for `/`, `/houston/` and `/demolition/`.
   - URL-inspect two or three `/houston/...` pages to confirm they are indexable.
   - Spot-check `/demolition`, `/junk-removal`, `/fencing-services`, `/site-clearing` and `/request-a-quote`.
