# Alleghany County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-alleghany-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 9 · index entries: 9 · sculpt scripts: 5 · canonical packaged scripts/models: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 2, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000827](04000827/README.md) | Rock House | Roaring Gap | `eaa23a6c-f836-48d0-a794-f847fde0657b` | held | HELD | 2.7 |
| [72000922](72000922/README.md) | Brinegar Cabin | Whitehead | `2cc61498-fcda-4a7a-ab9e-98853fa20c0f` | finished | PASS | 3.8 |
| [76001297](76001297/README.md) | Weaver, William, House | Piney Creek | `f37380b5-7550-4856-9973-2763ce5336f2` | held | HELD | [{'label': 'Final', 'scores': '3/4/3.5/4/2.5 = 3.4'}] |
| [79001656](79001656/README.md) | Doughton, Robert L., House | Laurel Springs | `f9f227c9-7210-444e-afdf-1900dd9bf603` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/4/3.5 = 3.7'}] |
| [79001657](79001657/README.md) | Alleghany County Courthouse | Sparta | `c894a524-2f4d-42cb-909c-7004f0965220` | held | HELD | [{'label': 'Final', 'scores': '2/3.5/3.5/4/2 = 3.0'}] |

## Census refs without a sculpt script yet

- 100007244 Downtown Sparta Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82003423 Crouse, Elbert, Farmstead — status unmatched, held: Farmstead (139-acre, log dwelling + barn/outbuildings); matches file has zero candidates within search radius/polygon. No defensible footprint for farmhouse.
- 91001492 Vogler, William T., Cottage — status unmatched, held: Cottage razed c.2000 (Rock House nomination: 'National Register 1991; razed 2000'; Wikipedia: demolished). Point-in-footprint candidate 393.4m2 score 90 is a replacement building on site, not the Vogler Cottage — rejected despite score.
- 91001506 Jarvis House — status unmatched, held: Nearest candidates 124.9m (248.3m2, too large for 36x18ft tri-gable I-house) and 173.2m (57.8m2, could be log house/outbuilding), both score 0. House sits ~250ft from SR1439 end; NRHP point offset, identity indefensible for either candidate.
