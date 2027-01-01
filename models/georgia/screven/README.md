# Screven County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-screven-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 5, "finished": 0, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000187](09000187/README.md) | Harris-Murrow-Trowell House | Oliver | `1c3f66b9-1101-44fb-860c-780435749936` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 100004899 Brier Creek Battlefield — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000959 Georgia Welcome Center — status unmatched, held: partial 57.8m2 footprint vs 155m2 core
- 77000443 Goodall, Seaborn, House — status unmatched, held: point 590m south rematch
- 83000240 Lines, Samuel Shepard, House — status unmatched, held: burned 1986
