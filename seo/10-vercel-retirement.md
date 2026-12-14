# Vercel duplicate (twoguysonejob.vercel.app): investigation and retirement plan

**Status: investigation done, nothing changed. Owner approval is required before any change to the Vercel project or deployments.**

## Findings (2026-12-14)

- `vercel.json` in the repo (`outputDirectory: "."`, no build) makes Vercel deploy every push of this repo. `https://twoguysonejob.vercel.app/` returns 200 with the same HTML as `main`.
- Nothing on the live site links to it. DNS for twoguysonejob.com points to Netlify, not Vercel.
- Its pages carry `rel=canonical` → `https://twoguysonejob.com/`, so Google should consolidate to the apex.
- Indexing: a `site:twoguysonejob.vercel.app` web search returned no pages from that host. This is a third-party search index, not Google's. It suggests the duplicate isn't indexed, but can't prove it.
- Remote branches `v0/dsantallana-8442-*` were created by Vercel v0. They're preserved.
- After this branch merges, the Vercel copy will also become the multi-page site (a full duplicate of every URL).

## Options

| Option | Effect | Risk | Recommendation |
|---|---|---|---|
| A. Leave as is | Duplicate stays; canonicals point to apex | Low SEO risk, but a confusing duplicate | Acceptable short term |
| B. **301 the Vercel host to the apex** with a host-conditional rule in `vercel.json` (below) | Every Vercel URL redirects to the same path on twoguysonejob.com; the project, history and account are kept | Very low. Netlify ignores `vercel.json` | **Recommended** |
| C. Pause/disconnect the Vercel project from Git (Vercel dashboard) | Stops new deployments; old deployment still served | Low | Optional after B |
| D. Delete the project | Irreversible | Loses history | Not recommended |

Ready-to-apply snippet for option B (**not committed; needs approval**):

```json
{
  "version": 2,
  "buildCommand": null,
  "outputDirectory": ".",
  "framework": null,
  "redirects": [
    { "source": "/:path*", "has": [{ "type": "host", "value": "twoguysonejob\\.vercel\\.app" }],
      "destination": "https://twoguysonejob.com/:path*", "permanent": true }
  ]
}
```

Notes (Vercel docs, checked 2026-12-14):
- The `has.host` value is a regular expression, so the dots are escaped.
- `permanent: true` returns **308**. Google treats 308 like 301.
- Per-deployment and preview URLs (`twoguysonejob-git-…vercel.app`) don't match this rule. That's harmless, because each page's canonical points to the apex.
- Alternative without code: Vercel dashboard → Project → Settings → Domains → Edit `twoguysonejob.vercel.app` → redirect. This only works if Vercel allows redirecting the production alias to an external domain. Check in the dashboard.
- Netlify ignores `vercel.json`, and `_redirects` already returns 404 for `/vercel.json` on the live site. So the change affects only Vercel.
- Rollback: revert the commit. The project, history and account are untouched.

**Implementation is ready as a one-line config change once the owner approves. It is not applied.**

Sources: https://vercel.com/docs/routing/redirects/configuration-redirects , https://johnkavanagh.co.uk/articles/redirect-a-default-vercel-subdomain-to-your-custom-domain/
