# Blaine County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-blaine-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 14 · packages built: 14 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 21, "finished": 4, "held": 10, "queued": 0, "unmatched": 7, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000869](08000869/README.md) | Hailey Masonic Lodge | Hailey | `1c066676-9328-4f85-8ca9-bf55963e8289` | held | held | — |
| [09000292](09000292/README.md) | Chase, Eben S. and Elizabeth S., House | Hailey | `6d615d05-d35e-455e-90a0-e2d668248aa7` | held | HELD | 3.2 |
| [09001162](09001162/README.md) | Rialto, Hotel, The | Hailey | `ce57677f-8cc6-4376-9d6f-d5bb5749875e` | held | HELD | 3.3 |
| [100000560](100000560/README.md) | Hailey Methodist Episcopal Church | Hailey | `206bb484-f1d3-4f79-88ac-8e3a3584c658` | finished | PASS | 3.5 |
| [11000613](11000613/README.md) | Fox--Worswick House | Hailey | `f9543bc8-e871-48af-851a-cb0d768d0848` | held | HELD | 3.3 |
| [75000624](75000624/README.md) | Miller, Henry, House | Bellevue | `2a8d37de-9e3a-42d2-9593-6f0864f50677` | held | HELD | 3.4 |
| [77000457](77000457/README.md) | Emmanuel Episcopal Church | Hailey | `0d55ec7c-2911-4cbc-8546-4751b17d6f9c` | held | held | — |
| [78001050](78001050/README.md) | Blaine County Courthouse | Hailey | `a25e8be7-8366-45ff-8260-854ac766f08c` | held | held | — |
| [78001051](78001051/README.md) | Pound, Homer, House | Hailey | `5b9ab153-9e32-400b-b9c0-66823c95ca01` | held | held | — |
| [82000321](82000321/README.md) | St. Charles of the Valley Catholic Church and Rectory | Hailey | `a3e13bd1-bc17-4e23-a2cb-218ee6e8a6ca` | finished | PASS | 3.5 |
| [83000279](83000279/README.md) | Fox, J. C., Building | Hailey | `7562de63-97e3-4651-a48a-134747b7d9ed` | finished | PASS | 3.5 |
| [83000280](83000280/README.md) | Greenhow and Rumsey Store Building | Ketchum | `0d89ef17-a90f-4f52-b90e-b0533207bfd1` | held | held | — |
| [83000281](83000281/README.md) | Watt, W. H., Building | Hailey | `452e0c7d-6146-4055-b9c2-69176414402f` | finished | PASS | 3.6 |
| [85002160](85002160/README.md) | Werthheimer Building | Hailey | `ff9143d7-63fb-492a-93db-2d059f7845d8` | held | held | — |

## Census refs without a sculpt script yet

- 07000005 Ketchum Ranger District Administrative Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003437 Fish Creek Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 80001294 Proctor Mountain Ski Lift — status unmatched, held: object: tier S, never forced into a building footprint
- 82000320 Bald Mountain Hot Springs — status unmatched, held: no defensible footprint: nearest candidate 3.2m score 36.8
- 82002506 Bellevue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000757 Gimlet Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000762 Cold Springs Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
