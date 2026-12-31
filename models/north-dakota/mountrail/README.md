# Mountrail County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-mountrail-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004541](100004541/README.md) | Wabek Consolidated School | Plaza | `3f0c5c8a-e87f-4f22-9518-dda7cedb38f5` | held | HELD | 3.0 |
| [78001992](78001992/README.md) | Mountrail County Courthouse | Stanley | `6d37d2ca-2472-45bf-8dca-7d1043feb4c0` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 100002693 Assyrian Muslim Cemetery — status unmatched, held: site: tier S/site, never forced into a building footprint (Assyrian Muslim Cemetery; 2005 replica prayer house is not the listed resource)
- 97000182 Great Northern Railway Underpass — status unmatched, held: structure: tier S, never forced into a building footprint (Great Northern Railway Underpass)
