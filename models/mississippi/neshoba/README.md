# Neshoba County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-neshoba-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 0, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001029](100001029/README.md) | Mt. Zion Methodist Church | Philadelphia | `46e19e0d-8a82-4cba-a366-eb69f39e7c5e` | held | HELD | 3.2 |
| [100006878](100006878/README.md) | Booker T. Washington High School | Philadelphia | `cf6e72fa-379e-45ac-bb8d-52ca0fa56df2` | held | HELD | 2.8 |
| [95000788](95000788/README.md) | US Post Office (Philadelphia), Old | Philadelphia | `ed699107-ba23-44b2-bde5-815777d15b06` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 05000280 Downtown Philadelphia Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002294 Neshoba County Fair Historic District — status unmatched, held: site: tier S, never forced into a building footprint
- 83000964 Philadelphia Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
