# Choctaw County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-choctaw-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 5 · census refs without sculpt: 5
- Index counts: `{"entries": 10, "finished": 0, "held": 5, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80003259](80003259/README.md) | Hugo Frisco Railroad Depot | Hugo | `45766941-77cd-42da-a81b-6bf96700a6c4` | held | HELD | 3.2 |
| [88001378](88001378/README.md) | Hugo Armory | Hugo | `35686ed8-78bf-4b2b-b5f0-b4f83c86ab46` | held | HELD | 3.0 |
| [88001379](88001379/README.md) | Hugo Public Library | Hugo | `8dbc65fa-5445-4bf3-9e1d-8a80e70728ae` | held | HELD | 3.1 |
| [88001380](88001380/README.md) | Speer School | Hugo | `c0480227-0ba5-460e-aaab-e6f4c335b8cc` | held | HELD | 3.2 |
| [88001381](88001381/README.md) | Spencerville School Campus | Spencerville | `40c3593c-088c-4a63-b9b5-de82c4f87b80` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 71000660 Chief's House — status unmatched, held: no defensible footprint: nearest candidate 31.8m score 8.2
- 75001562 Spencer Academy — status unmatched, held: site: tier S, never forced into a building footprint
- 80003260 Hugo Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82003673 Wilson, Willie W., House — status unmatched, held: no defensible footprint: nearest candidate 244.6m score 0.0
- 82003674 Everidge Cabin and Cemetery — status unmatched, held: no defensible footprint: nearest candidate 289.2m score 0.0
