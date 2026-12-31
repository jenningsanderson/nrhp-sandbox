# Anderson County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-anderson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 1, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001199](05001199/README.md) | Kirk, Sennett and Bertha, House | Garnett | `a10e1ff7-45e1-451b-9743-7d248e5e7c96` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/4/3 = 3.4'}] |
| [82002650](82002650/README.md) | Shelley-Tipton House | Garnett | `716dd33c-ff05-4c9f-ad1c-139ec1cb1bd6` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 72000483 Anderson County Courthouse — status unmatched, held: courthouse footprint missing Overture
- 75000703 Tipton, Samuel J., House — status unmatched, held: zero candidates
- 89002177 Spencer's Crossing Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
