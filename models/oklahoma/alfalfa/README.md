# Alfalfa County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-alfalfa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 7 · census refs without sculpt: 5
- Index counts: `{"entries": 12, "finished": 2, "held": 5, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001337](04001337/README.md) | Cherokee Friends Church | Cherokee | `1d88e79c-cf55-4b88-bd1c-251072923d3e` | held | HELD | 3.1 |
| [84002937](84002937/README.md) | Alfalfa County Courthouse | Cherokee | `f53e265f-e27f-4c60-a02b-74382d55cc6f` | finished | PASS | 3.8 |
| [84002941](84002941/README.md) | Aline IOOF Lodge No. 263 | Aline | `3e6fa274-080a-4297-8320-ef3934c2a204` | held | HELD | 3.4 |
| [84002944](84002944/README.md) | Carmen IOOF Home | Carmen | `fc970eb8-f954-48d3-897e-c09fe8932e1b` | held | HELD | 3.4 |
| [84002953](84002953/README.md) | Cherokee IOOF Lodge No. 219 | Cherokee | `55c5ec62-03f1-4a30-841b-8dc2ab94553b` | held | HELD | 2.8 |
| [88001371](88001371/README.md) | Cherokee Armory | Cherokee | `55c5ec62-03f1-4a30-841b-8dc2ab94553b` | held | HELD | 2.8 |
| [98000200](98000200/README.md) | Hotel Cherokee | Cherokee | `49e8e9e6-baf8-40ec-9938-03e8206df03e` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 70000526 Sod House — status unmatched, held: no defensible footprint: nearest candidate 207.5m score 0.0
- 83004152 Farmers' Exchange Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 83004153 Farmers' Federation Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 83004156 Ingersoll Tile Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 84002948 Carmen IOOF Lodge No. 84 — status unmatched, held: no defensible footprint: nearest candidate 23.6m score 16.4
