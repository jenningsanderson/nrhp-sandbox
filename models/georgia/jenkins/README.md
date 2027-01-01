# Jenkins County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-jenkins-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 5, "finished": 1, "held": 0, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001100](80001100/README.md) | Jenkins County Courthouse | Millen | `8f75d155-9b95-4f8d-8f4b-66f272ef5b59` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/3/5 = 3.80'}] |

## Census refs without a sculpt script yet

- 02000842 Millen High School — status unmatched, held: demolished 2011
- 71000280 Birdsville Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001564 Carswell Grove Baptist Church and Cemetery — status unmatched, held: destroyed arson 2014
- 96001340 Downtown Millen Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
