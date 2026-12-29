# Hill County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-hill-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 7, "finished": 6, "held": 1, "queued": 0, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000133](10000133/README.md) | Kiwanis Meeting Hall | Havre | `5c7cd8f6-14d1-4350-ba03-cb0c90b123c5` | finished | finished | — |
| [100010160](100010160/README.md) | Northern Montana College Girls Residence Hall | Havre | `582c5e63-bb49-474e-9805-b953652bbb0a` | finished | finished | — |
| [80002421](80002421/README.md) | Young--Almas House | Havre | `f5c9cca0-e802-48e1-aac2-0b34e249c60f` | finished | finished | — |
| [85003385](85003385/README.md) | Clack, H. Earl, House | Havre | `b5740f18-dac2-42f4-a241-775db415500a` | finished | finished | — |
| [86000682](86000682/README.md) | US Post Office and Courthouse--Havre Main | Havre | `d36ad1f3-5209-4867-ac98-26d1b9c57174` | finished | finished | — |
| [86001934](86001934/README.md) | Carnegie Public Library | Havre | `0a32b89c-7fc6-4ee5-b9d3-37693ae06357` | finished | finished | — |

## Census refs without a sculpt script yet

- 94000865  — status held, held: Merged/oversize footprint in latest Overture 2026-12-16.0: 832ac439 (1682.6m2, 61.5x45.6m) contains exact 140 1st Street + Old Station Brewing/Parker's places but also 114/124 1st Street neighbours; station+1958 addition is only part of polygon, footprint-fit <2.5/5, sculpting it would fabricate massing. Held census entry, no model file, needs footprint splitting.
