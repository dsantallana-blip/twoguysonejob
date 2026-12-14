# Open questions and owner actions

Answered 2026-12-14 (see CLAUDE.md §2–3): Netlify linked to GitHub; GA4 ID; Netlify Forms approved; .org email; GBP URL and categories; $1M GL; services split by city; Houston radius; multi-page approved; Vercel to retire with approval; brands.

## Decisions needed

| # | Question | Why | Blocks |
|---|---|---|---|
| 1 | **Approve merging the PR** after reviewing the Netlify deploy preview | Merging to `main` deploys production | Everything |
| 2 | Are the testimonials from **Marcus T. (Houston junk), Linda R. (Bexar shed demo), James V. (SA commercial demo)** real reviews from real customers? If yes, where were they left? | Not republished until confirmed (FTC rule on fake reviews) | Social proof |
| 3 | **Roofing**: `/roofing` had 343 impressions. It now 301s to `/request-a-quote/`. Do you offer roofing (or roofing estimates)? If not, the redirect stands | Accuracy | Redirect |
| 4 | Pages say "certificate of insurance on request". OK? | Commercial pages | Copy |
| 5 | The handyman page says **no plumbing or electrical work**. Correct? | Accuracy | Copy |
| 6 | Send real **Houston job photos** (playsets, gazebos, trampolines, hoops) | Houston pages use the few photos we have | Houston pages, GBP |
| 7 | Approve creating a **Houston GBP** (see `07-houston-local-strategy.md`) and decide on a Houston phone number | Map Pack visibility in Houston | Local SEO |
| 8 | Approve the **Vercel 301** (`10-vercel-retirement.md`, option B) | Remove the duplicate | Cleanup |
| 9 | Which Netlify plan is the account on (credit-based vs legacy Starter)? | Form submission limits | Forms |

## Owner actions (Netlify / Google UI; can't be done from the repo)

1. Netlify → Forms → **enable form detection**. Add an **email notification** to dsantallana@twoguysonejob.org for form `quote`. Redeploy, then test on the deploy preview.
2. GA4 → mark **`generate_lead`** and **`click_to_call`** as key events. Don't mark `form_submit`.
3. After merge, in GSC (Domain property): submit `https://twoguysonejob.com/sitemap.xml`, remove any old sitemap, URL-inspect `/`, `/houston/` and `/demolition/` and request indexing.
