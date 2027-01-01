# Conejos County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-conejos-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 4 · census refs without sculpt: 9
- Index counts: `{"entries": 13, "finished": 0, "held": 4, "queued": 0, "unmatched": 9, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000322](01000322/README.md) | S.P.M.D.T.U. Concilio Superior | Antonito | `a6cf7122-0eb5-4b03-95dd-00bfc57302bc` | held | HELD | 2.8 |
| [74000564](74000564/README.md) | Warshauer Mansion | Antonito | `e48f783b-3e95-42ad-82a5-5db746d2c739` | held | HELD | 2.7 |
| [75000503](75000503/README.md) | La Jara Depot | La Jara | `f4933c8b-6827-41db-bc0f-7cd12013b41b` | held | HELD | 3.0 |
| [94001013](94001013/README.md) | Palace Hotel | Antonito | `fe0e6d77-374e-40c2-96f0-5a393330bfb6` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 07000374 Denver & Rio Grande Railroad San Juan Extension (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000204 McIntire Ranch — status unmatched, held: site: tier S, never forced into a building footprint
- 100003274 Garcia-Espinosa-Garland Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100003275 Our Lady of Guadalupe Church — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100003276 St. Joseph’s Church — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000244 Pike's Stockade — status unmatched, held: site: tier S, never forced into a building footprint
- 75000502 Engine No. 463 — status unmatched, held: structure: tier S, never forced into a building footprint
- 79000601 Rio Grande Engine No. 168 — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000194 Costilla Crossing Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
