# Minidoka County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-minidoka-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 1, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000568](01000568/README.md) | Empire School | Rupert | `06bbb872-16de-4539-be93-e06d7042e9d0` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00001626 Rupert Town Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000074 Rupert Town Square Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000746 Minidoka Dam and Power Plant — status unmatched, held: structure: tier S, never forced into a building footprint
