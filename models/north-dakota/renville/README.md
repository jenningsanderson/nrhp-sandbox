# Renville County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-renville-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002989](85002989/README.md) | Renville County Courthouse | Mohall | `8327d82f-8e2f-4a24-a80f-fc5e30ce1cb7` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 78001994 Mckinney Cemetery — status unmatched, held: site: tier S (cemetery), never forced into a building footprint
