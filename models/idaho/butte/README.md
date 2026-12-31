# Butte County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-butte-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001303](01001303/README.md) | Arco Baptist Community Church | Arco | `957590a5-c1da-4435-b015-57b07efa2d5a` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.6'}] |
| [66000307](66000307/README.md) | Experimental Breeder Reactor No. 1 | Arco | `23edab1b-7ebe-4f4f-8b51-e7e5438d7bb9` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.8'}, {'label': 'Final', 'scores': '3/2.5/2.5/3/3 = 2.80'}] |

## Census refs without a sculpt script yet

- 100006698 Craters of the Moon National Monument Mission 66 Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000735 Goodale's Cutoff — status unmatched, held: site: tier S, never forced into a building footprint
