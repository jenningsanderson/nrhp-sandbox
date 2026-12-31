# Garfield County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-garfield-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 1, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000557](06000557/README.md) | Burwell Carnegie Library | Burwell | `8aeada65-bfb6-4790-9165-882608a8acc2` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 06000558 Hub Building — status unmatched, held: NRHP point ~95km from Burwell; point-in candidate wrong town/oversize; rematch at 180 Grand Ave required
- 85001005 Garfield County Frontier Fairgrounds — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000715 Burwell Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
