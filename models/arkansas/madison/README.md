# Madison County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-madison-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 2 · census refs without sculpt: 10
- Index counts: `{"entries": 12, "finished": 0, "held": 2, "queued": 0, "unmatched": 10, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004443](100004443/README.md) | Faubus, Orval E. , House | Huntsville | `30067814-bce8-4601-a834-85b1f8bf1f7b` | held | HELD | 2.6 |
| [93001253](93001253/README.md) | Madison County Courthouse | Huntsville | `933ff5c1-40fe-4299-95fd-eadc7b1d16f8` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 01000508 Williams House and Associated Farmstead — status unmatched, held: no defensible footprint: nearest candidate 152.5m score 30.0
- 04001033 Cannon Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 06000416 St. Paul School Building — status unmatched, held: no defensible footprint: nearest candidate 26.0m score 14.0
- 07001430 War Eagle Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000705 Huntsville Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010310 Wharton Creek Roadside Park — status unmatched, held: site: tier S, never forced into a building footprint
- 82002122 Bank of Kingston — status unmatched, held: no defensible footprint: nearest candidate 25.6m score 14.4
- 92001192 Enterprise School — status unmatched, held: no defensible footprint: nearest candidate 142.7m score 0.0
- 95000272 Pettigrew School — status unmatched, held: no defensible footprint: nearest candidate 83.5m score 0.0
- 99001350 Bunch Store — status unmatched, held: no defensible footprint: nearest candidate 21.1m score 18.9
