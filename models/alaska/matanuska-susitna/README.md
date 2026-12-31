# Matanuska-Susitna County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-matanuska-susitna-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 20
- Index counts: `{"entries": 28, "finished": 1, "held": 7, "queued": 0, "unmatched": 20, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000968](04000968/README.md) | Tryck, Blanche and Oscar, House | Wasilla | `018c55fa-14f4-48ed-804f-543f9381338f` | finished | PASS | [{'label': 'Final', 'scores': '4.0/2.5/3.0/3.5/4.0 = 3.40'}, {'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.80'}] |
| [04001106](04001106/README.md) | Whitney Section House | Wasilla | `d8bd0bc3-8558-4d12-a700-a3e3897a6a2d` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/2.0 = 2.80'}, {'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.0 = 3.10'}] |
| [13000129](13000129/README.md) | Campbell House | Palmer | `bbd9fd15-6603-4496-b658-40da2d8fb141` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.0/2.5 = 2.70'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.0/2.5 = 3.10'}] |
| [73000379](73000379/README.md) | Knik Site | Wasilla | `8e3f4ae7-2059-40aa-b0e5-cfc0781308c7` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.0/3.5/2.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.20'}] |
| [78000533](78000533/README.md) | Teeland's Country Store | Wasilla | `559d4113-55b0-49aa-998b-d18684cdc4ef` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/2.0 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.20'}] |
| [80000758](80000758/README.md) | Wasilla Elementary School | Wasilla | `aa3483b1-23cd-4b21-9e64-bcbef5198f8a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/1.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/1.5 = 3.00'}] |
| [82004905](82004905/README.md) | Fairview Inn | Talkeetna | `3db2fa7b-55e9-42eb-bdd8-56eb3b3c8624` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.0 = 3.10'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/2.0 = 3.30'}] |
| [91000777](91000777/README.md) | Puhl House | Palmer | `cb61b92f-16db-4822-9405-1b7b5acc94f0` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.0/3.5/2.0 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.20'}] |

## Census refs without a sculpt script yet

- 02000814 Talkeetna Airstrip — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 100001695 Old Willow Community Center — status unmatched, held: nearest candidate is new Willow Public Library/community center 1398m2 at 52m; documented 60x40ft old center (moved south 1992) has no separate footprint, tier C
- 100006829 High Ridge — status unmatched, held: no Overture candidates within search radius; NPS Text/Photos not digitized, tier C
- 13000617 Sutton Community Hall — status unmatched, held: no Overture candidates within search radius for documented 40x70ft Sutton Community Hall, tier C
- 74000440 Independence Mines — status unmatched, held: site: tier S, never forced into a building footprint
- 77000218 Wasilla Depot — status unmatched, held: no defensible footprint: candidates are Wasilla City Hall/Library/Museum 152m+ away; documented 33x52ft depot footprint absent, tier C
- 78000530 Palmer Depot — status unmatched, held: nearest footprint at NRHP point is 41m2 Brew HaHa Espresso stand; documented 93ft10in Palmer Depot footprint absent, tier C
- 78000531 Cunningham-Hall Pt-6,Nc-692W — status unmatched, held: object: tier S, never forced into a building footprint
- 78000532 Rebarchek, Raymond, Colony Farm — status unmatched, held: farm complex of ten buildings; nearest candidates 245m+ away, no defensible single footprint, tier C
- 80000757 United Protestant Church — status unmatched, held: no defensible footprint: nearest candidate is Palmer Jr Middle School 9305m2 at 26m; documented 84ft cruciform log church not in Overture near NRHP point, tier C
- 82002072 Wasilla Community Hall — status unmatched, held: no defensible footprint: nearest candidates 979m2 at 112m and 582m2 at 253m vs documented 30x50ft log hall + porches; identity not separable, tier C
- 91000773 Matanuska Colony Community Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000774 Hyland Hotel — status unmatched, held: nearest candidate is Denali Square Professional Building 2307m2 at 30m; documented 30x30ft Hyland Hotel footprint absent, tier C
- 91000775 Bailey Colony Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000776 Patten Colony Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000778 Herried House — status unmatched, held: no Overture candidates within search radius for documented 25x32ft Herried log house, tier C
- 91000779 Berry House — status unmatched, held: nearest candidates 220m+ away with no name/address convergence for documented Berry House, tier C
- 92000424 Curry Lookout — status unmatched, held: no Overture candidates within search radius at remote Curry Ridge lookout (140sqft hexagonal shelter), tier C
- 93000321 Talkeetna Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001631 Kirsch's Place — status unmatched, held: no Overture candidates within search radius at Kirsch Place / Fireweed Station Lodge site, tier C
