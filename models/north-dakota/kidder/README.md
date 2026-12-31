# Kidder County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-kidder-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000467](04000467/README.md) | First Presbyterian Church of Steele | Steele | `63cdee44-578e-43f3-85c8-be2500362606` | held | HELD | 3.2 |
| [100002253](100002253/README.md) | Robinson Hall | Robinson | `deccd7ad-bbe5-45df-b900-c41d965aff0d` | held | HELD | 3.3 |
| [85002985](85002985/README.md) | Kidder County Courthouse | Steele | `cc74cdd0-a4ac-4bfd-893c-97dac9107514` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 10000999 Crystal Springs Fountain — status unmatched, held: object: tier S/object, never forced into a building footprint (Crystal Springs Fountain)
