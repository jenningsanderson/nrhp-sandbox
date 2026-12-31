# Caribou County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-caribou-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 5, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79000787](79000787/README.md) | Hopkins, William, House | Soda Springs | `4c149219-77cf-4d44-a23f-14cb729e23ba` | finished | PASS | 3.8 |
| [87001582](87001582/README.md) | Caribou County Courthouse | Soda Springs | `80f06c29-668e-417c-8bf5-f90bb420ec72` | finished | PASS | 4.0 |
| [91001870](91001870/README.md) | Largilliere, Edgar Walter, Sr., House | Soda Springs | `95011a54-b403-4f3b-87bd-99a0c3d63a5c` | finished | PASS | 3.6 |
| [93000384](93000384/README.md) | Enders Hotel | Soda Springs | `2a8b37f4-9da1-46fd-963d-4af892d73776` | finished | PASS | 3.6 |
| [93000385](93000385/README.md) | Soda Springs City Hall | Soda Springs | `8cda659f-b8ea-4805-85e6-2ee03be0aa2e` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 75000627 Lander Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 80001297 Chesterfield Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000758 Grace Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
