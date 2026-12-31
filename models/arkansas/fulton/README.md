# Fulton County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-fulton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 11, "finished": 0, "held": 6, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001366](00001366/README.md) | Saddle Store | Saddle | `771876ec-e711-4c03-b674-66eaeeaf21cd` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.4'}] |
| [100006023](100006023/README.md) | Castleberry Building | Salem | `b59022ba-05ca-4dbb-93d0-3af2342cfddf` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |
| [75000386](75000386/README.md) | County Line School and Lodge | Gepp | `c32295ea-d6ba-467e-a6b7-ee019a0ccdc4` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.6'}] |
| [86002944](86002944/README.md) | Saint Andrew's Episcopal Church | Mammoth Spring | `f96d4644-24b9-4d82-aabd-4db8c44511b7` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/2 = 3.4'}] |
| [90001462](90001462/README.md) | Morris, T. H., House | Mammoth Spring | `ae7daf0b-a11a-4eca-8e6a-6cef5979436e` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.6'}] |
| [97000402](97000402/README.md) | Camp Methodist Church | Camp | `3fe5ed1c-6003-4663-bf2a-062527bf9a9b` | held | PASS | 3.8 |

## Census refs without a sculpt script yet

- 08001338 AR 289 Bridge Over English Creek — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000512 Mammoth Spring Dam and Lake — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001994 Green Valley Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13001104 Spring River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000617 Kansas City, Fort Scott and Memphis Railroad Depot — status unmatched, held: no defensible footprint: nearest candidate 77.6m score 0.0
