# Camden County, North Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-camden-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 7, "finished": 0, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80002805](80002805/README.md) | Lamb-Ferebee House | Camden | `4384289e-173f-486f-a74c-60f0a712109d` | held | HELD | 2.1 |
| [84001950](84001950/README.md) | Camden County Jail | Camden | `9f86f43a-e146-4e57-8e0e-8a59a85e42f9` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 72000928 Camden County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 104.3m score 15.4
- 72000929 Milford — status unmatched, held: no defensible footprint: nearest candidate 166.8m score 0.0
- 78001936 Abbott, William Riley, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 82003439 Grandy, Caleb, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 88000528 Dismal Swamp Canal — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
