# Roger Mills County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-roger_mills-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 1, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79002026](79002026/README.md) | Dorroh-Trent House | Hammon | `1909bec5-9700-4571-a189-32c1d6811b89` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 05000616 Break O'Day Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000633 Washita Battlefield National Historic Site — status unmatched, held: site: tier S, never forced into a building footprint
- 78002259 Antelope Hills — status unmatched, held: site: tier S, never forced into a building footprint
