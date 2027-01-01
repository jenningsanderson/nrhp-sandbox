# Fayette County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-fayette-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 0, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001020](80001020/README.md) | Fayette County Courthouse | Fayetteville | `758b42f1-05ff-439f-af75-da302c67c064` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |

## Census refs without a sculpt script yet

- 08000263 Holliday--Dorsey--Fife House — status unmatched, held: best score 11 wrong, house candidate score0 49.7m
- 100007866 Gay, Reuben, Place — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012528 Railroad Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
