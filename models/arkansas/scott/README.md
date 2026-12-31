# Scott County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-scott-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 6 · census refs without sculpt: 8
- Index counts: `{"entries": 14, "finished": 1, "held": 5, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000486](02000486/README.md) | Scott City County Jail, (Old) | Waldron | `05341f98-0a06-445f-ae02-b05d03580f78` | held | HELD | 3.2 |
| [06000081](06000081/README.md) | Bates School | Bates | `dc7d73d1-ae6e-472e-8ca4-c1976ad156ff` | held | PASS | 3.8 |
| [86001207](86001207/README.md) | Mount Pleasant Methodist Church | Waldron | `91e494e0-3965-4e76-9e99-9b206b94e5dd` | held | HELD | 3.6 |
| [93001094](93001094/README.md) | Poteau Work Center | Waldron | `93287cca-9cb9-440c-aa42-bd53a861ed0d` | finished | PASS | 3.6 |
| [93001095](93001095/README.md) | Poteau Work Center Residence No. 2 | Waldron | `3eef6317-ab2d-4326-922a-1128ef6535eb` | held | HELD | 3.2 |
| [98001127](98001127/README.md) | Forrester, C.E., House | Waldron | `43ab9525-a1bd-4666-9286-79288417b292` | held | PASS | 3.6 |

## Census refs without a sculpt script yet

- 02000602 Parks School — status unmatched, held: no defensible footprint: nearest candidate 2.2m score 37.8
- 06000464 Square Rock Dipping Vat — status unmatched, held: structure: tier S, never forced into a building footprint
- 06000466 Dooley Dipping Vat — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000943 Waldron Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004437 Waldron School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001971 Scott County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 0.8m score 39.2
- 93001082 Cold Spring — status unmatched, held: structure: tier S, never forced into a building footprint
- 93001096 Powder Magazine — status unmatched, held: structure: tier S, never forced into a building footprint
