# Emmet County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-emmet-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [86001426](86001426/README.md) | Thomsen Round Barn | Armstrong vicinity | `098967fc-e189-4791-bde8-0143642c3530` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 00000326 Brugjeld--Peterson Family Farmstead District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 98000869 Ellsworth Ranch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
