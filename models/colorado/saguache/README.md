# Saguache County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-saguache-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 0, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000710](08000710/README.md) | First Baptist Church of Moffat | Moffat | `57856bc9-8a9d-4c14-8ada-67a7313002fa` | held | HELD | 2.6 |
| [75000541](75000541/README.md) | Saguache School and Jail Buildings | Saguache | `8096ddcd-bdc2-460e-ac5f-ff2065664b0a` | held | HELD | 2.7 |
| [86000011](86000011/README.md) | Creststone School | Crestone | `0f824821-9a4e-43fe-93bb-e730aa5b5781` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 10000537 Sargents Water Tank, Denver and Rio Grande Railroad, Western Line — status unmatched, held: structure: tier S, never forced into a building footprint
- 100009333 Baca Land Grant No. 4-Baca Ranch Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000433 Saguache Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000926 Capilla de San Juan Bautista — status unmatched, held: no defensible footprint: nearest candidate 263.7m score 0
