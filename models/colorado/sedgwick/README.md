# Sedgwick County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-sedgwick-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000019](04000019/README.md) | Union Pacific Railroad Julesburg Depot | Julesburg | `5708ec5a-95e9-4ab7-b0cc-fa2867c3cab9` | held | HELD | 3.1 |
| [07000345](07000345/README.md) | Sedgwick County Courthouse | Julesburg | `79744be6-feb3-44f3-a776-173f6bb00c60` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 100011624 Gibello's Caves — status unmatched, held: site: tier S, never forced into a building footprint
