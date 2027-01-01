# Candler County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-candler-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 0, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000840](02000840/README.md) | Metter High School | Metter | `c66e792d-34be-438e-8dce-198b3f09daf9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |
| [02001291](02001291/README.md) | Candler County Jail | Metter | `b056bc1b-fb79-42dd-9af5-6b35b2d214c3` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}] |
| [80000984](80000984/README.md) | Candler County Courthouse | Metter | `50a6b84a-b6a0-4754-bce0-f8035b018992` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}] |

## Census refs without a sculpt script yet

- 11000578 Metter Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001429 South Metter Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
