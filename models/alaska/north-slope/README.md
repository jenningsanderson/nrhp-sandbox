# North Slope County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-north-slope-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 6, "finished": 0, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80004563](80004563/README.md) | Point Barrow Refuge Station | Barrow | `30f2d4f7-2f42-4dd3-94a8-37c73eff73a5` | held | HELD | 3.4 |
| [83003447](83003447/README.md) | Utkeagvik Church Manse | Barrow | `54ef1e74-9634-4b82-91ec-ab5407aa6635` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 00000264 Prudhoe Bay Oil Field Discovery Well Site — status unmatched, held: site: tier S, never forced into a building footprint
- 71001093 Leffingwell Camp Site — status unmatched, held: site: tier S, never forced into a building footprint
- 80004555 Aluakpak — status unmatched, held: site: tier S, never forced into a building footprint
- 80004564 Rogers-Post Site — status unmatched, held: site: tier S, never forced into a building footprint
