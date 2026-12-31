# Hettinger County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-hettinger-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 6, "finished": 2, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000822](07000822/README.md) | Neuburg Congregational Church | Mott | `2aeebff1-c5fa-4648-b1e7-e6f8825dc609` | finished | PASS | 3.5 |
| [100009697](100009697/README.md) | Erickson, Andrew, Barn | Hettinger | `82043096-8313-43bd-bead-0786ca7d6ab8` | held | HELD | 2.7 |
| [80002916](80002916/README.md) | Hill, Dr. S. W., Drug Store | Regent | `51252b87-c667-43fe-be33-a21c0e6cf455` | held | HELD | 2.9 |
| [83001937](83001937/README.md) | Riverside | New England | `52fba3b8-85f6-4c73-8d31-69af5ad034b9` | held | HELD | 3.3 |
| [85002984](85002984/README.md) | Hettinger County Courthouse | Mott | `9a5c92a4-2495-4043-8c73-c3b87242d1df` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 08000902 Stern, John and Fredricka (Roth), Homestead — status unmatched, held: no defensible footprint: Stern homestead house-barn absent from Overture (nearest building 546m), photos not digitized
