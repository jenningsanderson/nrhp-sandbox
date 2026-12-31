# Mineral County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-mineral-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 6, "finished": 0, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100008397](100008397/README.md) | Zang’s Hotel and Annex | Creede | `cf7717ff-f67c-4d6b-8dac-cc8d0512feaf` | held | HELD | 2.0 |
| [76000563](76000563/README.md) | Wagon Wheel Gap Railroad Station | Creede | `712c4dde-4542-4917-8c39-1f6ff42ac73e` | held | HELD | 2.5 |

## Census refs without a sculpt script yet

- 100003643 Wagon Wheel Gap Fluorspar Mine and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004210 Wagon Wheel Gap Hot Springs Resort — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006753 Bachelor-Commodore Mine Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001552 Sevenmile Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
