# Beckham County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-beckham-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 10 · census refs without sculpt: 3
- Index counts: `{"entries": 13, "finished": 2, "held": 8, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000654](00000654/README.md) | Sayre Rock Island Depot | Sayre | `315a42c1-998b-4317-8349-cf39b9dfa631` | finished | PASS | 3.6 |
| [02000169](02000169/README.md) | Danner, J.W., House | Sayre | `c2fafa3e-0b2f-468e-ab66-7837a9cae6ee` | held | HELD | 2.9 |
| [04000130](04000130/README.md) | Sayre Champlin Service Station | Sayre | `f96f6234-0d43-4ec5-a2f4-eb21c022bb40` | held | HELD | 2.6 |
| [04000520](04000520/README.md) | West Winds Motel | Erick | `3fe23086-4696-4f9b-bb7e-e0e7c4166405` | held | HELD | 2.8 |
| [76001554](76001554/README.md) | Whited Grist Mill | Elk City | `None` | held | HELD | 2.3 |
| [83002072](83002072/README.md) | Hedlund Motor Company Building | Elk City | `None` | held | HELD | 2.8 |
| [83004162](83004162/README.md) | Storm House | Elk City | `None` | held | HELD | 3.1 |
| [84002968](84002968/README.md) | Beckham County Courthouse | Sayre | `None` | held | HELD | 3.1 |
| [95000028](95000028/README.md) | Magnolia Service Station | Texola | `None` | finished | PASS | 3.6 |
| [95000043](95000043/README.md) | Casa Grande Hotel | Elk City | `None` | held | HELD | 2.5 |

## Census refs without a sculpt script yet

- 02000972 Sayre Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000127 Sayre City Park — status unmatched, held: site: tier S, never forced into a building footprint
- 79001987 First National Bank — status unmatched, held: no candidate footprint within 300m of NRHP point
