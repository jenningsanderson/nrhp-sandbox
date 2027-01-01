# Costilla County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-costilla-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 6 · census refs without sculpt: 7
- Index counts: `{"entries": 13, "finished": 0, "held": 6, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003273](100003273/README.md) | Chama Sociedad Proteccion Mutua de Trabajadores Unidos (SPMDTU) Lodge Hall | Chama | `ed333df7-9f52-417a-bf80-3854e496f196` | held | HELD | 3.3 |
| [12000089](12000089/README.md) | Iglesia de la Inmaculada Concepcion | Charma | `1bad19b8-8ce2-4f97-b0da-8276fada175f` | held | HELD | 2.9 |
| [12000090](12000090/README.md) | Iglesia de San Pedro y San Pablo | San Pedro | `72a7a3fe-294f-4a2c-9637-5f3131221088` | held | HELD | 3.0 |
| [12000091](12000091/README.md) | Capilla de Viejo San Acacio | Viejo San Acacio | `80b6748b-eea3-4970-a7b4-5520b7f31e48` | held | HELD | 3.0 |
| [12000144](12000144/README.md) | Iglesia de San Francisco de Assisi | San Francisco | `53667131-f4ae-408f-abfa-2b2a4368e956` | held | HELD | 3.3 |
| [97001281](97001281/README.md) | Salazar, A.A., House | San Luis | `ec29173e-ef7b-4662-82a5-e6cca481502a` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 02001146 Rito Seco Creek Culvert — status unmatched, held: structure: tier S, never forced into a building footprint
- 03001361 San Luis Southern Railway Trestle — status unmatched, held: structure: tier S, never forced into a building footprint
- 100009205 "Sierras y Colores" Mural — status unmatched, held: object: tier S, never forced into a building footprint
- 13000523 Capilla de San Isidro — status unmatched, held: no defensible footprint: nearest candidate 128.0m score 0
- 70000156 Fort Garland — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000837 Plaza de San Luis de la Culebra — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000195 San Luis Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
