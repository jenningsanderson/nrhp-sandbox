# Denali County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-denali-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 5, "finished": 0, "held": 0, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 100002780 Kantishna Roadhouse — status unmatched, held: no Overture building within 600m of NRHP point; 19.6x23ft two-story log roadhouse not in Overture
- 100004070 Mount McKinley National Park Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004765 Quigley, Fannie, House — status unmatched, held: no Overture building within 600m of NRHP point; 29x24ft L-shaped residence not in Overture
- 100007567 Little Annie Mine and Camp Site — status unmatched, held: site: tier S, never forced into a building footprint
- 100007576 Peter Nelson Cabin Site — status unmatched, held: site: tier S, never forced into a building footprint
