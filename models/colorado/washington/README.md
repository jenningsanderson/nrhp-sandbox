# Washington County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-washington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001397](07001397/README.md) | Akron Gymnasium | Akron | `08230915-efaa-4cca-baeb-7d129b1b4db5` | held | HELD | 3.0 |
| [100000952](100000952/README.md) | Farmers State Bank of Cope | Cope | `d112c4ab-6ebd-492d-a4e5-e06f2ac1e5f9` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 02001135 Plum Bush Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 02001136 West Plum Bush Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
