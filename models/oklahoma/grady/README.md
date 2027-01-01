# Grady County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-grady-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 5 · census refs without sculpt: 7
- Index counts: `{"entries": 12, "finished": 3, "held": 2, "queued": 0, "unmatched": 7, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000131](05000131/README.md) | Grady County Courthouse | Chickasha | `f7105f03-3fe5-42f0-a76f-0d35ebb9481f` | held | HELD | 3.4 |
| [05001416](05001416/README.md) | Verden Separate School | Chickasha | `38dd4c1a-bf48-43af-8d80-fa7c197388f3` | finished | PASS | 3.6 |
| [14000297](14000297/README.md) | Griffin House | Chickasha | `34aaceef-c70d-4bd2-bb8f-e06754c978e7` | held | HELD | 3.3 |
| [85000699](85000699/README.md) | Rock Island Depot | Chickasha | `75c28595-e722-4e24-86f5-02665dffce91` | finished | PASS | 3.7 |
| [94001509](94001509/README.md) | US Post Office and Federal Courthouse | Chickasha | `fdc59a06-e801-498f-bbc1-4778f7c5e394` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 01000950 Oklahoma College for Women Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000515 New Hope Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 280.6m score 0.0
- 05000132 Chickasha Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001149 Silver City Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 11000638 Knippelmeir Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000484 Minco Armory — status unmatched, held: no candidate footprint within 300m of NRHP point
- 96001489 Pocasset Gymnasium — status unmatched, held: no candidate footprint within 300m of NRHP point
