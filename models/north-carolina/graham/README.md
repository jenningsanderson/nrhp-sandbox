# Graham County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-graham-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 8 · index entries: 8 · sculpt scripts: 1 · canonical packaged scripts/models: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 8, "finished": 1, "held": 0, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000883](07000883/README.md) | Graham County Courthouse | Robbinsville | `200df160-e0b5-4246-bcb0-405c4af4fd7a` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 04000464 Cheoah Hydroelectric Development — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000465 Tapoco Lodge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000466 Santeetlah Hydroelectric Development — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001462 Fontana Hydroelectric Project — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006902 Robbinsville Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002314 George, Charles Noden, House — status unmatched, held: no defensible footprint: nearest candidate 130.2m score 0.0
- 93000885 Snowbird Mountain Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
