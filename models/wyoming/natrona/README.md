# Natrona County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-natrona-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 36 · sculpt scripts: 21 · packages built: 21 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 36, "finished": 13, "held": 8, "queued": 0, "unmatched": 15, "publishableRefs": 13}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000270](01000270/README.md) | Bishop House | Casper | `923d9fec-33f3-4d72-a0be-4af44a0c970e` | finished | PASS | 3.6 |
| [01000791](01000791/README.md) | Ohio Oil Company Building | Casper | `923b7501-fd0f-4cec-85e5-8cd853023342` | finished | PASS | 4.2 |
| [05000926](05000926/README.md) | Masonic Temple | Casper | `dba893fe-de3a-42bc-b94e-9622b4968af8` | finished | PASS | 3.6 |
| [08001005](08001005/README.md) | Grant Street Grocery and Market | Casper | `96f03135-d067-4fa6-90d2-95bc37d7d1c7` | finished | PASS | 3.7 |
| [09000455](09000455/README.md) | Odd Fellows Building | Casper | `d8516e3a-2a9d-42ca-90cb-2d22e9acd9e9` | finished | PASS | 3.5 |
| [15000856](15000856/README.md) | Turner--Cottman Building | Casper | `84539ff3-411f-415c-acbe-a443b3b3dfba` | finished | PASS | 3.7 |
| [16000229](16000229/README.md) | Dean Morgan Junior High School | Casper | `6409a05a-ff9d-45fa-8bbb-00d7535adf04` | finished | PASS | 3.6 |
| [83004302](83004302/README.md) | Midwest Oil Company Hotel | Casper | `165b0c7c-ed26-4e23-95ae-49e041b118bc` | finished | PASS | 3.8 |
| [83004303](83004303/README.md) | Townsend Hotel | Casper | `ddd596ca-c922-4014-8aae-5a21aec2efa1` | held | HELD | 3.3 |
| [87002296](87002296/README.md) | Chicago and Northwestern Railroad Depot | Powder River | `3fd83e7a-dae9-4c37-b6a1-d87ba548e315` | held | HELD | 3.5 |
| [93000037](93000037/README.md) | Rialto Theater | Casper | `e1f85e4e-694e-4b1a-9a5c-38ae2b52e084` | finished | PASS | 3.6 |
| [93001186](93001186/README.md) | Consolidated Royalty Building | Casper | `19ae4323-ff6c-4fcd-85a4-fcddbf32ce01` | finished | PASS | 3.5 |
| [93001187](93001187/README.md) | Casper Fire Department Station No. 1 | Casper | `d52c8e8e-cba4-44bd-b363-218e2338b24a` | finished | PASS | 3.8 |
| [93001491](93001491/README.md) | Natrona County High School | Casper | `eae01de5-acca-4d94-8418-1d9d29ad4b06` | held | HELD | 3.3 |
| [94000041](94000041/README.md) | Tribune Building | Casper | `19728304-8e2a-44d4-9081-6fbf99e68b66` | held | HELD | 3.4 |
| [94000042](94000042/README.md) | Casper Motor Company--Natrona Motor Company | Casper | `160ff10e-879b-48b9-8ace-bbd759a84b99` | held | HELD | 3.3 |
| [94000043](94000043/README.md) | North Casper Clubhouse | Casper | `2c715474-0ab8-4b8a-8b01-2533f69b0faa` | held | HELD | 3.4 |
| [96001631](96001631/README.md) | Church of Saint Anthony | Casper | `f3d65d3e-0f26-44af-8576-e222fc92f352` | held | HELD | 3.4 |
| [96001632](96001632/README.md) | Elks Lodge No. 1353 | Casper | `509a6195-ddf6-4700-8f49-9ada3c6306af` | finished | PASS | 3.7 |
| [96001633](96001633/README.md) | Roosevelt School | Casper | `4b636f8d-1bab-4faa-b232-88b020a9c721` | held | HELD | 3.4 |
| [98001536](98001536/README.md) | Casper Federal Building | Casper | `88750eb2-8a4d-4e2b-b61b-a0cc3476e6a8` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 01000789 Casper Army Air Base — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012463 Ormsby Home — status unmatched, held: held-unmatched evidence: firm footprint match (house+garage) but NPS Text/Photos PDFs are placeholders (listed 2025-12-29, not posted), Mapillary 0, no photo/description found; sculpting would be invention, re-fetch NPS PDFs then sculpt
- 16000732 Casper Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000757 Independence Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 71000887 Fort Caspar — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000888 Pathfinder Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 74002028 Teapot Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 75001905 Bridger Immigrant Road---Waltman Crossing — status unmatched, held: site: tier S, never forced into a building footprint
- 76001959 Split Rock, Twin Peaks — status unmatched, held: site: tier S, never forced into a building footprint
- 76002282 Fort Caspar (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77001383 Martin's Cove — status unmatched, held: site: tier S, never forced into a building footprint
- 78002831 Big Horn Hotel — status unmatched, held: held-unmatched demolished: Big Horn Hotel destroyed by fire 17 Feb 1985; tiny unnamed candidates rejected, no model
- 82001834 Stone Ranch Stage Station — status unmatched, held: held-unmatched: no Overture footprint within ~390m of NRHP point in local extracts; nearest buildings are larger later ranch/agricultural buildings excluded by nomination (footprint missing)
- 85000428 DUX Bessemer Bend Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88002609 South Wolcott Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
