# Custer County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-custer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 3 · census refs without sculpt: 8
- Index counts: `{"entries": 11, "finished": 1, "held": 2, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000523](04000523/README.md) | Y Service Station and Cafe | Clinton | `4afbb3a8-cf12-4389-80eb-6269d704eb03` | finished | PASS | 3.8 |
| [84002998](84002998/README.md) | Crawford House | Clinton | `3078894b-c14b-4c1c-bfd8-98f6f5fbdf9d` | held | HELD | 3.2 |
| [94000281](94000281/README.md) | Clinton Armory | Clinton | `15c0917e-0f05-44e6-8911-1415556c78e5` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 04000944 McLain Rogers Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000335 Thomas Community Building — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83002084 Owl Blacksmith Shop — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84003004 Science Building — status unmatched, held: no candidate footprint within 300m of NRHP point
- 85000488 Pyeatt's, J. J., General Store — status unmatched, held: no candidate footprint within 300m of NRHP point
- 85000489 Broadway Hotel — status unmatched, held: no candidate footprint within 300m of NRHP point
- 85003426 First National Bank of Custer City — status unmatched, held: no candidate footprint within 300m of NRHP point
- 94000492 Weatherford Armory — status unmatched, held: no candidate footprint within 300m of NRHP point
