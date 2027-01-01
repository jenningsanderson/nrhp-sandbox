# Mille Lacs County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-mille_lacs-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 1, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000756](77000756/README.md) | Mille Lacs County Courthouse | Milaca | `f658aaaf-a89e-419b-9f28-ec3e0df315b0` | finished | PASS | 3.6 |
| [85001907](85001907/README.md) | Gile, Ephraim C., House | Princeton | `14206b14-e77f-453a-8a75-bd45f173d7ee` | held | HELD | 2.6 |
| [85001922](85001922/README.md) | Dunn, Robert C., House | Princeton | `6dd27e64-26b5-4b08-9a72-318ab08b9122` | held | HELD | 2.8 |
| [85002201](85002201/README.md) | Milaca Municipal Hall | Milaca | `50da0a7e-c232-4ff0-b886-f11c8c1c8d3d` | held | HELD | 2.4 |

## Census refs without a sculpt script yet

- 77000757 Great Northern Depot — status unmatched, held: building unmatched: nearest fragment 37.9m2 / next wrong proportions for 32x200ft depot
- 85002333 Onamia Municipal Hall — status unmatched, held: building unmatched: nearest candidate 84.4m score0
- 98000685 Bridge No. 3355--Kathio Township — status unmatched, held: structure: tier S, never forced into a building footprint
