# Edwards County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-edwards-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000006](05000006/README.md) | Palace Theater | Kinsley | `878c398c-7000-4223-bee7-9e16b723d565` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/3/2 = 3.30'}] |

## Census refs without a sculpt script yet

- 07001479 Kinsley Civil War Monument — status unmatched, held: object: tier S, never forced into a building footprint
- 93000943 Gano Grain Elevator and Scale House — status unmatched, held: structure: tier S, never forced into a building footprint
