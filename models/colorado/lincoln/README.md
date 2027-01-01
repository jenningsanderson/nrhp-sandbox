# Lincoln County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000038](03000038/README.md) | Limon Railroad Depot | Limon | `bce2cb64-65a7-4b7d-a9cd-f669ca86e07d` | finished | PASS | 3.8 |
| [08000692](08000692/README.md) | Hugo Municipal Pool | Hugo | `ca477092-5f05-480a-8d66-6318487aa290` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 100002680 Rock Island Snow Plow No. 95580 — status unmatched, held: structure: tier S, never forced into a building footprint
