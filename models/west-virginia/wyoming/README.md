# Wyoming County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wyoming-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 3, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000168](10000168/README.md) | Wyco Church | Mullens | `10285239-5f0a-41b4-bb9e-6b260048179d` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.60'}] |
| [79002607](79002607/README.md) | Wyoming County Courthouse and Jail | Pineville | `f3d687de-e838-4c50-b0c1-b0931c809f85` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/4.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.70'}] |
| [90001775](90001775/README.md) | Itmann Company Store and Office | Itmann | `3b28e9a8-2744-4fc2-84b3-7cc038e26e50` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/2.5/3.5/3.0 = 3.10'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.60'}] |

## Census refs without a sculpt script yet

- 93001233 Mullens Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
