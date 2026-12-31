# Otero County, New Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-otero-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 11 · census refs without sculpt: 13
- Index counts: `{"entries": 24, "finished": 3, "held": 8, "queued": 0, "unmatched": 13, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000510](00000510/README.md) | US Post Office--Alamogordo | Alamogordo | `fc7ca587-2076-411e-9488-bddd09bb16e4` | held | HELD | 3.2 |
| [03000734](03000734/README.md) | Alamogordo Woman's Club | Alamogordo | `f94da225-2fd6-4353-8e2a-2da0e8f1a262` | held | HELD | 3.0 |
| [04001588](04001588/README.md) | St. Joseph Apache Mission Church | Mescalero | `c0b866ec-0592-46f6-9597-9a1dd09b5774` | held | HELD | 3.3 |
| [100011237](100011237/README.md) | Orogrande School | Orogrande | `77bb8f6a-227c-47a9-9061-3b85e91d4d17` | held | HELD | 3.1 |
| [79001544](79001544/README.md) | La Luz Pottery Factory | La Luz | `a7ed842c-2390-45f1-953b-e5385c853b97` | held | HELD | 3.2 |
| [80002559](80002559/README.md) | Garcia, Juan, House | La Luz | `d550e355-1da6-423a-a124-1b6fec69ab57` | held | HELD | 3.1 |
| [80002561](80002561/README.md) | Queen Anne House | La Luz | `8c109b29-ab05-4e0e-9890-f81a3b257545` | held | HELD | 3.4 |
| [80002562](80002562/README.md) | Sutherland, D. H., House | La Luz | `a12e66fe-9217-46bd-84f5-dc1b3c107d84` | held | HELD | 3.1 |
| [88001564](88001564/README.md) | Administration Building | Alamogordo | `1457211b-c145-41f7-ae97-40e7f1dae460` | finished | PASS | 3.5 |
| [88001565](88001565/README.md) | Auditorium and Recreation Building | Alamogordo | `606287db-8bd1-4a5c-afce-5e569a1030ab` | finished | PASS | 3.5 |
| [88001566](88001566/README.md) | Central Receiving Building | Alamogordo | `57acbef6-a66e-49c9-9458-a57c76dd46b1` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 03001511 Jackson House — status unmatched, held: queued rematch: candidates 283-300m, no convergence
- 15000948 Bridge A 249-Cloudcroft, New Mexico — status unmatched, held: structure: tier S, never forced into a building footprint
- 79001543 Mexican Canyon Trestle — status unmatched, held: structure: tier S, never forced into a building footprint
- 79001545 Tularosa Original Townsite District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002560 La Luz Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002563 Circle Cross Ranch Headquarters — status unmatched, held: queued rematch: no candidates, 4-building complex
- 87002484 Wofford Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002486 Bluewater Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002487 Weed Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002488 Carrisa Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 88000751 White Sands National Monument Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001567 Infirmary Building — status unmatched, held: queued rematch: point ~850m north of campus; candidates thin strips not 40x80ft building; rematch at campus
- 89000476 Mayhill Administrative Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
