# Cavalier County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-cavalier-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 2, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [89001752](89001752/README.md) | US Post Office--Langdon | Langdon | `5aab8ef7-7084-431c-893f-44b3875214ba` | finished | PASS | 4.0 |
| [98001341](98001341/README.md) | Roxy Theatre | Langdon | `55134d95-cd96-4aa8-b41c-5801e977c522` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 100003053 RSL-3 — status unmatched, held: structure: tier S, never forced into a building footprint (43-acre Remote Sprint Launch site, hardened RLOB + 16 launch stations, mostly underground)
