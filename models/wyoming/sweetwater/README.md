# Sweetwater County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-sweetwater-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 27 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 27, "finished": 6, "held": 10, "queued": 0, "unmatched": 11, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001306](08001306/README.md) | 130 E Flaming Gorge Way (Sweetwater Auto Company, Green River Downtown Historic District Building No. 3) | Green River | `d0420a21-4fa2-459c-b4fd-279bcd0301ea` | held | HELD | 2.9 |
| [100003142](100003142/README.md) | Outlaw Inn | Rock Springs | `aa55c2c6-0253-4e20-82de-75968e031086` | held | HELD | 2.4 |
| [100009187](100009187/README.md) | Morris House | Green River | `e996d234-e022-47c2-b5ed-3ef4ba43e383` | held | HELD | 2.1 |
| [15000858](15000858/README.md) | Bairoil Town Hall | Bairoil | `d29abbed-ed06-43df-a626-dce733eced99` | held | HELD | 3.1 |
| [15000929](15000929/README.md) | Saints Cyril and Methodius Catholic Church and Rectory | Rock Springs | `88dd87ac-6402-42a5-84f9-94df35fbf2a0` | finished | PASS | 3.5 |
| [80004053](80004053/README.md) | City Hall | Rock Springs | `77ca743c-b757-48e3-b95e-6edad66554f9` | held | HELD | 2.9 |
| [80004054](80004054/README.md) | First National Bank Building | Rock Springs | `7d62c03a-a0c0-4c60-a3be-21ebed430c45` | finished | PASS | 3.8 |
| [82001838](82001838/README.md) | Sweetwater Brewery | Green River | `3efa5647-aa6f-4264-bb68-93c7500abf9a` | finished | PASS | 3.5 |
| [83004305](83004305/README.md) | South Superior Union Hall | South Superior | `c4dcf4b5-09d5-4a54-b1be-6bc2366d056a` | finished | PASS | 3.8 |
| [86000355](86000355/README.md) | Gras House | Rock Springs | `9ca001a4-5ec9-4e22-95a8-1186669684b9` | held | HELD | 3.3 |
| [87002303](87002303/README.md) | Reliance School and Gymnasium | Reliance | `e95b9918-322c-49a7-add9-ea93e942c6d0` | finished | PASS | 3.5 |
| [91000619](91000619/README.md) | Reliance Tipple | Reliance | `0fd3693e-14cc-4582-8e1e-92380e8f42d2` | held | HELD | 2.7 |
| [93001383](93001383/README.md) | Rock Springs Elks' Lodge No. 624 | Rock Springs | `89f1a4db-0b8d-4e97-b768-aefd9711adb8` | finished | PASS | 3.6 |
| [97001326](97001326/README.md) | Our Lady Sorrows Catholic Church | Rock Springs | `58c4221c-d8a2-4631-b130-e8348f9fdfc3` | held | HELD | 3.3 |
| [97001601](97001601/README.md) | Slovenski Dom | Rock Springs | `a1e6c411-b1c4-4ea6-9e55-36912d4053b1` | held | HELD | 3.0 |
| [98000909](98000909/README.md) | Taliaferro House | Rock Springs | `180bc421-963b-4d30-9a22-4efeac44df3d` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 68000056 Expedition Island — status unmatched, held: site: tier S, never forced into a building footprint
- 70000678 Granger Station — status unmatched, held: site: tier S, never forced into a building footprint
- 70000679 Point of Rocks Stage Station — status unmatched, held: site: tier S, never forced into a building footprint
- 76001962 Parting of the Ways — status unmatched, held: site: tier S, never forced into a building footprint
- 78002832 Red Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 85000439 ETD Bridge over Green River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000440 ETR Big Island Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000871 Stewart, Elinore Pruitt, Homestead — status unmatched, held: held-unmatched: remote log ruin, no Overture building footprint within 340m of NRHP polygon centroid in 2026-12-16.0
- 93001492 Downtown Rock Springs Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001630 Wardell Court Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001535 US Post Office--Green River — status unmatched, held: held-unmatched: extant as Sweetwater County Historical Museum, but candidates are narrow ML strips vs 5x6-bay building; rematch against latest Overture/OSM outline owed
