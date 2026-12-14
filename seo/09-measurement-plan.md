# Measurement plan: GA4 + Netlify Forms (2026-12-14)

## Decision: gtag.js only, no GTM

- GA4 property "Two Guys One Job Website", Measurement ID **G-1VEKW4QYQM** (owner-provided).
- **GTM-NGCGFXXV** was fetched (`googletagmanager.com/gtm.js?id=GTM-NGCGFXXV`) on 2026-12-14. Its only tag is GA4 `G-1VEKW4QYQM`. Installing GTM **and** gtag would double-count page views, so the site uses gtag.js directly, with events in `assets/js/site.js` under version control.
- If GTM is wanted later (e.g. for Google Ads), **replace** gtag with GTM and move the events into GTM. Never run both.
- The old placeholder `G-XXXXXXXXXX` is removed.

## Events

| Event | When | Parameters | Key event? |
|---|---|---|---|
| `page_view` | Automatic (gtag config) | `content_group` (`home`, `houston-assembly`, `san-antonio-services`, `company`, `conversion`) | no |
| `click_to_call` | Any `tel:` link click | `link_location` (header, hero, sticky_bar, footer, cta_band, form_hint, body…), `page_path` | **yes** |
| `email_click` | Any `mailto:` click | `link_location`, `page_path` | optional |
| `quote_form_start` | First input in a quote form | `page_path` | no |
| `generate_lead` | **Only after Netlify returns 2xx** for the AJAX POST | `form_name`, `service`, `market`, `page_path` | **yes (primary)** |
| `quote_form_error` | Network error or non-2xx | `error`, `page_path` | no |

Enhanced Measurement's automatic `form_submit` fires on any submit attempt, including failures. **Do not mark `form_submit` as a key event.** Mark `generate_lead` and `click_to_call` instead (GA4 → Admin → Events / Key events). This meets the owner rule "do not count unsuccessful form submissions as conversions".

**Verified by the owner on Deploy Preview #1 (2026-12-14):**
- GA4 Realtime showed page_view, first_visit, session_start, user_engagement, form_start, quote_form_start, **generate_lead** and **click_to_call**.
- A Netlify test submission showed the success message, the email notification arrived, and the entry appeared in the Forms dashboard.

The custom events may take up to 24–48 h to appear under Admin → Events. Then mark `generate_lead` and `click_to_call` as key events: once per event, no default value.

Validated locally (Playwright, 2026-12-14): a mocked 200 response gave `quote_form_start` + `generate_lead` and a success message. A mocked 500 gave `quote_form_error` and an error message with phone/email fallback, with **no** `generate_lead`. An empty submit sent nothing and fired no event.

Traffic sources come from GA4's standard acquisition reports. Service-page performance comes from the `content_group` and landing-page reports.

## Netlify Forms

- Form `quote` (`data-netlify="true"`, honeypot field `company_website`). Fields: name*, phone*, email, zip*, market*, service*, brand_model, timing, message, source_page. Without JS, it posts to `/thank-you/` (noindex).
- **Pricing check (docs.netlify.com, 2026-12-14):**
  - On credit-based plans (all new accounts since 2025, and the default since Apr 2026), form submissions don't consume credits and are unlimited.
  - Legacy plans (Starter) allow 100 submissions per site per month, after which the Forms add-on is needed.
  - On any plan, if a Free-plan account exhausts its 300 monthly credits (bandwidth/builds), **sites pause until next month**. This small static site is unlikely to hit that, but watch the usage page.
  - **Owner: confirm which plan the account is on** (Netlify → Team → Billing).
- **Done by owner 2026-12-14:** form detection enabled, email notification (any form) → dsantallana@twoguysonejob.org, end-to-end test passed on the preview. Steps kept below for reference.
- Netlify UI steps:
  1. Site configuration → Forms → **Enable form detection**, then redeploy. Forms are detected at deploy time.
  2. Forms → Form notifications → Add notification → **Email notification** → `dsantallana@twoguysonejob.org`, form `quote`.
  3. Optional: turn on Netlify's built-in spam filtering (Akismet). The honeypot is already in the markup.
  4. After deploy, submit one real test on the deploy preview and confirm (a) it appears under Forms, (b) the email arrives, (c) GA4 DebugView shows `generate_lead`.
