# Anson County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-anson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 7 · index entries: 7 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 7, "finished": 0, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [12000601](12000601/README.md) | Barrett--Faulkner House | Peachland | `49bdeb43-c882-4afb-ad80-ca94d10e8e64` | held | HELD | 2.4 |
| [72000923](72000923/README.md) | Boggan-Hammond House and Alexander Little Wing | Wadesboro | `ca2979ce-b908-4f8e-989f-acbc15e935c5` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 15000201 Westview Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 87001161 US Post Office — status unmatched, held: no defensible footprint: nearest candidate 175.5m score 0.0
- 89000496 Horne, Billy, Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001526 Chambers--Morgan Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000425 Wadesboro Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
