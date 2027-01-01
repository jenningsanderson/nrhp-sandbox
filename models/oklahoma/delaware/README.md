# Delaware County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-delaware-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 0, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100009663](100009663/README.md) | Delaware School, District No. 64 | Jay | `7552f9b9-7d8b-4f1f-b67b-ef8ca41aa0f1` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}] |
| [76001561](76001561/README.md) | Saline District Courthouse | Rose | `242d99ff-41fb-4f4a-9601-6be509c5e30b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82001495](82001495/README.md) | Corey House/Hotel | Grove | `8279bb7e-b919-4c0d-8eb8-210ea018a9dc` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |

## Census refs without a sculpt script yet

- 72001061 Splitlog Church — status unmatched, held: no defensible footprint: nearest candidate 236.5m score 0.0
- 72001062 Hildebrand Mill — status unmatched, held: no candidate footprint within 300m of NRHP point
- 77001092 Polson Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
