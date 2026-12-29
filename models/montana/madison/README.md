# Madison County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-madison-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 9, "finished": 7, "held": 2, "queued": 0, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000103](02000103/README.md) | Byam, Dr. Don L., House | Nevada City | `2bbbaea5-3096-4338-b4b3-7f9932e199f8` | finished | finished | — |
| [02000104](02000104/README.md) | Finney House | Nevada City | `b40f7f62-438e-48f5-8640-9b62a5719dbb` | finished | finished | — |
| [15000150](15000150/README.md) | Doncaster Round Barn | Twin Bridges | `becc98d9-4833-446c-b2ee-eca12b0113e0` | finished | finished | — |
| [76001124](76001124/README.md) | Robbers Roost | Alder | `1ea34d5c-e23e-411f-9dcf-07ccaef46271` | held | held | — |
| [85003380](85003380/README.md) | Saint Mary of the Assumption | Laurin | `bd77306d-739c-464c-bf4b-028486eeabd5` | finished | finished | — |
| [86002933](86002933/README.md) | O'Brien, William, House | Sheridan | `0201efa5-d48f-4488-9b5f-489ce544e9c5` | finished | finished | — |
| [86003672](86003672/README.md) | Christ Episcopal Church and Rectory | Sheridan | `4532be32-6bd9-4c41-ac13-f45660d4b4e3` | finished | finished | — |
| [94000138](94000138/README.md) | Rossiter, H. D., Building | Sheridan | `5d01b323-0235-49ae-94a4-2835e9bee1eb` | finished | finished | — |

## Census refs without a sculpt script yet

- 87001266  — status held, held: No footprint within 300m in latest Overture. Held census, no model file.
