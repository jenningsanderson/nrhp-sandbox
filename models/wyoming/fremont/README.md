# Fremont County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-fremont-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 30 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 19
- Index counts: `{"entries": 30, "finished": 4, "held": 7, "queued": 0, "unmatched": 19, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000083](03000083/README.md) | Jackson Park Town Site Addition Brick Row | Lander | `292e9986-e815-42fa-8095-4aa4ec774023` | held | HELD | 3.2 |
| [100004423](100004423/README.md) | Amoretti, Welty, Helmer & Co Bank | Dubois | `aa2438b1-bdbe-4026-b589-2c6fb0f1acfa` | finished | PASS | 3.6 |
| [100009595](100009595/README.md) | St. Andrew's Episcopal Church | Atlantic City | `006c4450-bcf1-4827-9d9e-b82a047f0ba3` | held | HELD | 3.2 |
| [71000886](71000886/README.md) | Faith Hall | Ethete | `68c55f36-efb9-4ef3-9065-45fef792f9b6` | held | HELD | 2.7 |
| [78002826](78002826/README.md) | Delfelder Schoolhouse | Riverton | `1bcf1315-93e7-4bab-b26d-e9b216781a5d` | held | HELD | 3.4 |
| [78002827](78002827/README.md) | Riverton Railroad Depot | Riverton | `3ed89127-b141-479e-b25c-d345e19e2370` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.0 / 3.0 / 2.5 / 3.00 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.0 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |
| [79003680](79003680/README.md) | Welty's General Store | Dubois | `f6adc15e-fa54-437b-a77a-f7450159fdf1` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.0 / 2.5 / 2.5 / 2.0 / 2.60 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.0 / 2.0 / 3.00 (footprint/massing/roof/facade/identity/mean)'}] |
| [82004333](82004333/README.md) | Brooks Lake Lodge | Dubois | `229f01e4-ba9f-4700-89c5-cabf1ebe2af4` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 3.0 / 2.5 / 2.5 / 2.0 / 2.50 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.5 / 3.0 / 2.0 / 3.00 (footprint/massing/roof/facade/identity/mean)'}] |
| [85000869](85000869/README.md) | Atlantic City Mercantile | Atlantic City | `f3e8324b-1329-4eb2-8e27-7f2adf9ba55c` | finished | PASS | 3.5 |
| [87000782](87000782/README.md) | US Post Office and Courthouse--Lander Main | Lander | `191239fd-ab70-422d-8770-11887f5ce2ea` | finished | PASS | 3.6 |
| [94001135](94001135/README.md) | King, C. H., Company, and First National Bank of Shoshoni | Shoshoni | `94d4ef70-5154-49f0-805e-d7259ddf11dc` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 07000371 T Cross Ranch Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009578 Chief Washakie Hot Springs Site — status unmatched, held: site: tier S, never forced into a building footprint
- 12000055 South Pass City Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12001054 Carpenter Hotel Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000754 South Pass — status unmatched, held: site: tier S, never forced into a building footprint
- 69000188 Fort Washakie Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000367 Union Pass — status unmatched, held: site: tier S, never forced into a building footprint
- 70000670 South Pass City — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001931 Shoshone-Episcopal Mission — status unmatched, held: held-unmatched demolished/complex: Mission House destroyed by fire 2016; surviving church candidates unnamed ML, none name/position/form-convergent, site plan/HABS owed
- 80004047 Hamilton City — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000420 ELS Bridge over Big Wind River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000421 BMU Bridge over Wind River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000422 ELY Wind River Diversion Dam Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 87000700 Lander Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000434 Quien Sabe Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000999 Torrey Lake Club/Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001026 Diamond A Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001249 CM Ranch and Simpson Lake Cabins — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001382 Twin Pines Lodge and Cabin Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
