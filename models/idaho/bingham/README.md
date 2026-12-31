# Bingham County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-bingham-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 17 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 17, "finished": 1, "held": 11, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000174](10000174/README.md) | Lincoln Creek Day School | Fort Hall | `26722128-b86a-429e-8117-5d85d410fb58` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |
| [100005363](100005363/README.md) | Just, Nels and Emma, House | Firth | `f30f5f10-9951-4885-918a-d5c8d45baffb` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/4 = 3.2'}, {'label': 'Final', 'scores': '3/3/3/4/4 = 3.4'}] |
| [74000731](74000731/README.md) | Blackfoot Railway Depot | Blackfoot | `7f0f5619-677e-4eb7-9298-1e700fa75ee7` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [77000456](77000456/README.md) | Blackfoot LDS Tabernacle | Blackfoot | `dfd13ffa-baa4-48b3-b1f5-047b50cdcf37` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.2'}, {'label': 'Final', 'scores': '4/3/3/4/3 = 3.4'}] |
| [78001049](78001049/README.md) | Nuart Theater | Blackfoot | `d591de8c-dcc1-42f0-8112-3916029496ae` | held | HELD | [{'label': 'Final', 'scores': '2/2/3/3/3 = 2.6'}, {'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}] |
| [79000775](79000775/README.md) | Blackfoot I.O.O.F. Hall | Blackfoot | `bfbc164f-1aba-4aa6-a2c6-36765b7443dc` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [79000776](79000776/README.md) | Idaho Republican Building | Blackfoot | `284c2b05-e013-4380-b143-21fc71df5cdb` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [79000778](79000778/README.md) | St. Paul's Episcopal Church | Blackfoot | `093a64ff-23de-4add-9811-59f657773a3e` | finished | PASS | 3.6 |
| [79000779](79000779/README.md) | Standrod Bank | Blackfoot | `bfbc164f-1aba-4aa6-a2c6-36765b7443dc` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}, {'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}] |
| [82000319](82000319/README.md) | Jones, J. W., Building | Blackfoot | `bfbc164f-1aba-4aa6-a2c6-36765b7443dc` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/2 = 2.8'}, {'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}] |
| [84001019](84001019/README.md) | Ross Fork Oregon Short Lines Railroad Depot | Fort Hall | `b9643611-8751-4e83-91e4-35d6b6246012` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.2'}, {'label': 'Final', 'scores': '4/3/3/3/3 = 3.2'}] |
| [89000128](89000128/README.md) | US Post Office--Blackfoot Main | Blackfoot | `86abf1e9-9b7c-4b2a-9f92-6acc3589a214` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |

## Census refs without a sculpt script yet

- 01000864 Eastern Idaho District Fair Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000732 Fort Hall Site — status unmatched, held: site: tier S, never forced into a building footprint
- 79000777 North Shilling Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000277 Ross Fork Episcopal Church — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 83000278 Shilling Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
