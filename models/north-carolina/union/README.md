# Union County, North Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-union-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 11, "finished": 0, "held": 2, "queued": 3, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [71000619](71000619/README.md) | Monroe City Hall | Monroe | `09ebd416-1a67-41c1-bade-4630120c705a` | held | HELD | 2.5 |
| [85000482](85000482/README.md) | US Post Office--Monroe | Monroe | `f8a0c4f9-29aa-45a8-a75a-61cecd76bdba` | held | HELD | 2.4 |

## Census refs without a sculpt script yet

- 04000569 Piedmont Buggy Factory — status queued, held: queued rematch: nearest 40.5m likely office not factory; factory-sized candidate 42.9m fails match rules
- 14000992 Wingate Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000620 Union County Courthouse — status queued, held: queued rematch: NRHP point displaced into Moore County, top candidates are Moore County courthouse - wrong building rejected
- 73001370 Pleasant Grove Camp Meeting Ground — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82003518 Sikes, John C., House — status queued, held: queued rematch: nearest 103.6m commercial-scale, wrong for house; no defensible footprint
- 87002201 Waxhaw--Weddington Roads Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002202 Monroe Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002204 Monroe Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001773 Waxhaw Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
