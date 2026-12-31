# Kiowa County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-kiowa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000029](09000029/README.md) | S.D. Robinett Building | Greensburg | `4860904d-2056-4123-89fd-19e4fdd2cb7e` | finished | PASS | 3.6 |
| [87001253](87001253/README.md) | Fromme-Birney Round Barn | Mullinville | `92dd62ca-4bb8-4bf9-844b-ffe164ea6a9b` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 72000507 Greensburg Well — status unmatched, held: structure: tier S, never forced into a building footprint
