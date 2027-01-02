# Alexander County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-alexander-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 3 · index entries: 3 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004324](100004324/README.md) | Taylorsville Milling Company Roller Mill | Taylorsville | `89fcb56f-f418-4906-a7d4-0933d6637343` | held | HELD | 3.0 |
| [82001279](82001279/README.md) | Lucas Mansion | Hiddenite | `4f11f915-6e8f-492d-97dc-bd23bd105107` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 100010675 Downtown Taylorsville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
