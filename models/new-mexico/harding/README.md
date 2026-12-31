# Harding County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-harding-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [87000895](87000895/README.md) | Harding County Courthouse | Mosquero | `a2adf8f4-4857-4b04-81d5-a7f3f59f3565` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/2.5/3.5/4.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |

## Census refs without a sculpt script yet

- 96000265 Bueyeros School — status unmatched, held: queued rematch: candidates 97.6/116.9m score 0, no name/road evidence; school indistinguishable from neighbours
