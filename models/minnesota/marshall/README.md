# Marshall County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-marshall-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000938](02000938/README.md) | Taralseth, K.J., Company | Warren | `260777f8-e84a-4945-a1c4-d5e29566e647` | held | HELD | 2.2 |
| [73000983](73000983/README.md) | Larson Mill | Argyle | `5e090fb2-026f-45a2-8e19-190105452f10` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 89001667 Old Mill State Park WPA/Rustic Style Historic Resources — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
