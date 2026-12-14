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
    { "source": "/:path*", "has": [{ "type": "host", "value": "twoguysonejob.vercel.app" }],
      "destination": "https://twoguysonejob.com/:path*", "permanent": true }
  ]
}
```

Preview deployments on other `*.vercel.app` hosts would be unaffected (the rule matches only the production alias).
