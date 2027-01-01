# Harper County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-harper-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 7 · census refs without sculpt: 6
- Index counts: `{"entries": 13, "finished": 0, "held": 7, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78002236](78002236/README.md) | Fox Hotel | Laverne | `d1c14161-4e4e-4ebe-b6df-f832a09705b1` | held | HELD | 3.1 |
| [83002087](83002087/README.md) | I.O.O.F. Building of Buffalo | Buffalo | `568ffed5-e902-4756-b0ca-d3c7a0eba447` | held | HELD | 2.5 |
| [83002088](83002088/README.md) | Monhollow Artificial Stone House | Buffalo | `b0bf6dd0-6b43-4ed2-a550-7a0d3616fd4f` | held | HELD | 2.3 |
| [83002089](83002089/README.md) | Page Soddy | Buffalo | `05490fd8-07b7-4714-8f82-63fad2ab605f` | held | HELD | 2.6 |
| [84003034](84003034/README.md) | Clover Hotel | Laverne | `3b1e62c6-3ec1-477a-ab2f-2549d993b2e6` | held | HELD | 2.9 |
| [84003041](84003041/README.md) | Harper County Courthouse | Buffalo | `25586311-443a-4409-9629-b9341f20f3ec` | held | HELD | 2.7 |
| [84003046](84003046/README.md) | M.K. and T. Depot in Laverne | Laverne | `04b76677-a1e6-4c38-9712-a52b4d63d28c` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 83002070 Old Settler's Irrigation Ditch — status unmatched, held: site: tier S, never forced into a building footprint
- 83004176 Farmers' Co-op Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 83004177 Feuquay Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 84003044 Laverne's North Main Street District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003048 Sharp Lumberyard — status unmatched, held: no defensible footprint: nearest candidate 11.5m score 28.5
- 88001367 Buffalo City Park Pavilion — status unmatched, held: structure: tier S, never forced into a building footprint
