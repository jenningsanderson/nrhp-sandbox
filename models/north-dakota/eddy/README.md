# Eddy County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-eddy-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012548](100012548/README.md) | Sheyenne Bar | Sheyenne | `5c84739d-8b29-49c6-b45b-2494f0f18017` | held | HELD | 3.1 |
| [85002981](85002981/README.md) | Eddy County Courthouse | New Rockford | `283c9385-bd99-4c2b-ac85-9d8802c99e1e` | finished | PASS | 3.7 |
| [89001750](89001750/README.md) | US Post Office--New Rockford | New Rockford | `1c9d184a-4c38-434b-a805-4dcf7cf3ff30` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 86002748 Marriage, Sylvanus, Octagonal Barn — status unmatched, held: no defensible footprint: no candidate within 213m; nearest farm buildings east do not match 64ft-diameter octagonal barn (29ft/side, south entry, west hay dormer, octagonal cupola)
- 86002749 Myhre, Jens, Round Barn — status unmatched, held: removed/demolished: NPS removal 2015, ND SHPO memo 'building has been demolished'; candidates 48.6/72.6m are 53-63m2, far too small for 80ft round barn; no model
- 97000173 New Rockford Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (New Rockford Bridge)
