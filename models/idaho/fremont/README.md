# Fremont County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-fremont-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 14, "finished": 6, "held": 0, "queued": 0, "unmatched": 8, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005620](100005620/README.md) | Albaugh, Eleanor, Cabin | Island Park | `51618b49-d42a-43ab-a4c8-1c6e4095c7ff` | finished | PASS | 3.8 |
| [79000788](79000788/README.md) | Sack, Johnny, Cabin | Big Springs | `b844af57-59f2-44c4-a2de-1e2341c6cb33` | finished | PASS | 3.8 |
| [79000789](79000789/README.md) | Fremont County Courthouse | St. Anthony | `1947ff17-4c6d-4cc8-87e4-11b98e7a3f87` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3.5/4/3 = 3.50'}] |
| [89000136](89000136/README.md) | US Post Office--St. Anthony Main | St. Anthony | `aa4e4e3d-7797-4063-914c-f4bbee495667` | finished | PASS | 3.6 |
| [94000131](94000131/README.md) | Big Falls Inn | Island Park | `0440a45c-0f6b-47a1-9898-39a465db04f1` | finished | PASS | 3.6 |
| [94001452](94001452/README.md) | Sherwood, Joseph, House and Store | Island Park | `b2d05eb9-4300-4db1-9672-64227e440ad2` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00000742 Crabtree, Glen and Addie, Cabin — status unmatched, held: no defensible footprint: nearest candidate 439.0m score 0.0
- 100008209 Rankin Auto Court — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000344 Idaho State Industrial School Women's Dormitory — status unmatched, held: no defensible footprint: nearest candidate 456.8m score 0.0
- 86001184 Bishop Mountain Lookout — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001508 Island Park Land and Cattle Company Home Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000756 Conant Creek Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000761 St. Anthony Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000763 Independent Order of Odd Fellows Hall — status unmatched, held: no defensible footprint: nearest candidate 219.0m score 0.0
