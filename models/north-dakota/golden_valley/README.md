# Golden Valley County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-golden_valley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002983](85002983/README.md) | Golden Valley County Courthouse | Beach | `72a29425-1012-42a2-ad51-c10564e41d5d` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 82001313 Sentinel Butte Public School — status unmatched, held: demolished/delisted: NPS Weekly List 2023-11-17 REMOVED 2023-11-15 (status Removed in census); no extant building to model, nearby rotated rectangles are not the school
