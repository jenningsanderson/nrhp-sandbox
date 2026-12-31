# Bowman County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-bowman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000313](08000313/README.md) | Schade, Emma Petznick and Otto, House | Bowman | `1b7508b0-5120-4515-abfc-dd7f65b71a31` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 80002907 Fort Dilts — status unmatched, held: site: tier S, never forced into a building footprint
