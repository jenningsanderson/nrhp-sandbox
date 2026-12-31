# Barber County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-barber-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [71000303](71000303/README.md) | Nation, Carry A., House | Medicine Lodge | `5033d8ba-c848-4139-8253-279d2ee1e716` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.6'}] |

## Census refs without a sculpt script yet

- 69000059 Medicine Lodge Peace Treaty Site — status unmatched, held: site: tier S, never forced into a building footprint
