# Creek County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-creek-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 31 · sculpt scripts: 17 · census refs without sculpt: 14
- Index counts: `{"entries": 31, "finished": 4, "held": 13, "queued": 0, "unmatched": 14, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000221](02000221/README.md) | Frank, John, House | Sapulpa | `311f539c-cd17-463f-8580-729c986bdf6c` | held | HELD | 3.3 |
| [04000522](04000522/README.md) | Beard Motor Company | Bristow | `0130a101-7a3c-4c2e-b9e9-290fd311b5ec` | held | HELD | 3.4 |
| [07000912](07000912/README.md) | Bristow Firestone Service Station | Bristow | `008aa10d-472b-4a2d-9e60-beb324ccb8e1` | finished | PASS | 3.5 |
| [100000768](100000768/README.md) | Creek Masonic Lodge No. 226 | Bristow | `512f0787-9030-494b-b472-5ab66d74c2f0` | held | HELD | 3.2 |
| [100005554](100005554/README.md) | House Building | Bristow | `63c36335-55e9-4abb-8c7c-f540ddaa3770` | held | HELD | 3.0 |
| [100010278](100010278/README.md) | St. George Episcopal Church | Bristow | `a4c5929a-4c7d-419a-bb96-86ce956f7f62` | held | HELD | 3.0 |
| [79001992](79001992/README.md) | Bristow Presbyterian Church | Bristow | `d516f73a-4381-47e6-acc6-f34c9e418d4c` | held | HELD | 3.5 |
| [80003262](80003262/README.md) | McClung House | Sapulpa | `8bf153fd-5863-4374-b4c5-cdc87452c7f8` | held | HELD | 3.4 |
| [81000460](81000460/README.md) | Santa Fe Depot | Drumright | `c961217e-b535-4b1a-a76a-6104efd9e7d4` | held | HELD | 3.3 |
| [81000461](81000461/README.md) | Tidal School | Drumright | `e42455ee-75cc-4dea-86ae-ffde6bebbdf5` | held | HELD | 3.4 |
| [82003678](82003678/README.md) | Drumright, Aaron, House | Drumright | `4b4a02ed-ed29-466f-8109-50eb5457efe4` | finished | PASS | 3.5 |
| [82003679](82003679/README.md) | First United Methodist Church of Drumright | Drumright | `c8111dc7-4a4f-46f3-9f87-b32b7b6ca38f` | held | HELD | 3.4 |
| [82003682](82003682/README.md) | Meacham Building | Oilton | `02c4f2b2-6e22-4aaf-8a1b-2c757a961af6` | held | HELD | 3.4 |
| [85000679](85000679/README.md) | Creek County Courthouse | Sapulpa | `f2d3d18d-f22e-479c-aa95-704999b48242` | finished | PASS | 3.6 |
| [95000033](95000033/README.md) | Bristow Tire Shop | Bristow | `770580f1-2b04-457d-98ff-626605aba1de` | held | HELD | 3.4 |
| [95000034](95000034/README.md) | Texaco Service Station | Bristow | `ade1d7d9-9bdc-47f1-acad-534f623d9135` | finished | PASS | 3.5 |
| [99001423](99001423/README.md) | Berryhill Building | Sapulpa | `2430123b-95db-450e-971e-94cd117a91fc` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 02000975 Sapulpa Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001237 Little Deep Fork Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 04000128 West Sapulpa Route 66 Roadbed — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000797 Tank Farm Loop Route 66 Roadbed — status unmatched, held: structure: tier S, never forced into a building footprint
- 14000593 Depew Route 66 Segment — status unmatched, held: structure: tier S, never forced into a building footprint
- 16000619 Klingensmith Park Amphitheater — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 81000462 Washington School — status unmatched, held: no defensible footprint: nearest candidate 9.4m score 30.6
- 82003677 Drumright Gasoline Plant No. 2 — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82003680 Fulkerson, J. W., House — status unmatched, held: no defensible footprint: nearest candidate 2.7m score 37.3
- 82003681 Jackson, Barnett, No. 11 Oil Well — status unmatched, held: site: tier S, never forced into a building footprint
- 82003683 Markham School and Teacherage — status unmatched, held: no defensible footprint: nearest candidate 223.9m score 0.0
- 83002083 Wheeler No. 1 Oil Well — status unmatched, held: site: tier S, never forced into a building footprint
- 95000031 Bridge No. 18 at Rock Creek — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000032 Bristow Motor Company Building — status unmatched, held: no defensible footprint: nearest candidate 12.5m score 27.5
