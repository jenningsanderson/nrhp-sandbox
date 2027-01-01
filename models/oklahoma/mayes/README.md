# Mayes County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-mayes-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 6, "finished": 0, "held": 0, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 03000883 Pensacola Dam — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000668 Union Mission Site — status unmatched, held: site: tier S, never forced into a building footprint
- 71000669 Cabin Creek Battlefield — status unmatched, held: site: tier S, never forced into a building footprint
- 83002091 Farmers and Merchants Bank — status unmatched, held: no defensible footprint: nearest candidate 199.9m score 0.0
- 83002092 Lewis Ross/Cherokee Orphan Asylum Springhouse — status unmatched, held: no defensible footprint: nearest candidate 306.0m score 0.0
- 83002093 Territorial Commercial District — status unmatched, held: no defensible footprint: nearest candidate 16.6m score 23.4
