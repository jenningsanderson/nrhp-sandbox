# Haines County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-haines-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 6, "finished": 0, "held": 1, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000756](80000756/README.md) | Government Indian School | Haines | `82231e15-e133-4c4c-a79e-420a870f11a2` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 01000967 Anway, Charlie, Cabin — status unmatched, held: no defensible footprint: nearest candidate 253.8m away, 411m2 (cabin is T-plan log, ~40m2); not in Overture near NRHP point
- 72000190 Fort William H. Seward — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000376 Pleasant Camp — status unmatched, held: no defensible footprint: surviving Men's Quarters documented 35x28ft two-story log; nearest candidates are modern Customs/border-station buildings (479/236/59m2, 26-36m), none matching; historic building may be demolished - not forced
- 75000332 Eldred Rock Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000358 Porcupine District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
