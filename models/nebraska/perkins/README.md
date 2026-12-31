# Perkins County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-perkins-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 1, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [90000969](90000969/README.md) | Perkins County Courthouse | Grant | `f819a51b-a14a-414a-ad2d-ba5d22575a49` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 100002170 Venango Public School — status unmatched, held: no school-sized footprint among candidates; possibly demolished/ML-fragmented; wider rematch needed
- 96000025 Grant Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000066 Grant City Park — status unmatched, held: site: tier S, never forced into a building footprint
