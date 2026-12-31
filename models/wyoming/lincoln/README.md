# Lincoln County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 2, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000919](13000919/README.md) | Fossil Oregon Short Line Depot | Kemmerer | `1013b721-ce99-441d-92c4-f0a4d6e8310e` | finished | PASS | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.0 / 2.5 / 2.5 / 2.90 (footprint/massing/roof/facade/identity/mean)'}] |
| [76001958](76001958/README.md) | Penney, J. C., House | Kemmerer | `1590425e-0770-4789-9ebd-7b9bf330a677` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 2.5 / 3.0 / 3.5 / 2.5 / 2.80 (footprint/massing/roof/facade/identity/mean)'}] |
| [84000385](84000385/README.md) | Lincoln County Courthouse | Kemmerer | `e30f567a-dc53-4e63-a95c-fb455bcd6fd7` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 3.0 / 2.0 / 3.0 / 3.5 / 2.80 (footprint/massing/roof/facade/identity/mean)'}] |
| [85003222](85003222/README.md) | Rock Church | Auburn | `e3ec77a7-bfe3-43d3-86a9-523e5c8245b0` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.0 / 2.5 / 2.5 / 1.5 / 2.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [87000786](87000786/README.md) | US Post Office--Kemmerer Main | Kemmerer | `42de4bad-b862-4fbe-bbdc-aa09ea15ac42` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 03001339 Haddenham Cabin — status unmatched, held: held-unmatched: extant 3.7x2.4m trail cabin, no Overture footprint (nearest 312m, wrong size)
- 69000193 Names Hill — status unmatched, held: site: tier S, never forced into a building footprint
- 78002830 Penney, J. C., Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000889 Salt River Hydroelectric Powerplant — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
