# Putnam County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-putnam-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 5, "finished": 0, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000775](00000775/README.md) | Putnam County Courthouse | Winfield | `82115da3-5971-46d7-b660-7425562aed87` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |

## Census refs without a sculpt script yet

- 07000783 Hoge, James W., House — status unmatched, held: no defensible footprint: nearest candidate 8.7m score 31.3
- 11000931 Winfield Toll Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001009 Buffalo Town Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000266 Asbury House — status unmatched, held: no defensible footprint: nearest candidate 10.4m score 29.6
