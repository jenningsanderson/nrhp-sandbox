# Beaver County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-beaver-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 0, "held": 5, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74001654](74001654/README.md) | Lane Cabin | Beaver City | `9fadb70c-af4c-4438-b01a-2979ecb1b1a2` | held | HELD | 3.0 |
| [74001655](74001655/README.md) | Presbyterian Church | Beaver City | `2a894d2f-3689-44b0-84e4-ccba8ed568cd` | held | HELD | 3.4 |
| [83002069](83002069/README.md) | Knowles Grain Elevator | Knowles | `a05f6b8f-174a-4030-a55d-6be716db26ff` | held | HELD | 2.6 |
| [84002964](84002964/README.md) | Beaver County Courthouse | Beaver City | `75d4eb24-c2a9-4272-bbfe-2db46f317fca` | held | HELD | 3.2 |
| [99001087](99001087/README.md) | Gate School | Gate | `d126bab6-779e-4d2b-affc-4b2698a2ed87` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 83002071 Turpin Grain Elevator — status unmatched, held: no defensible footprint: nearest candidate 228.3m score 0.0
- 83004159 Floris Grain Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
