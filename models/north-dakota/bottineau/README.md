# Bottineau County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-bottineau-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000532](06000532/README.md) | Main, North Dakota School of Forestry, Old | Bottineau | `55c3dda5-0998-44c8-9ae0-d218e0847d08` | held | HELD | 3.4 |
| [13000138](13000138/README.md) | Swedish Zion Lutheran Church | Souris | `5eb09cc8-6d0d-4eee-b98f-6858349386f9` | finished | PASS | 3.5 |
| [88000986](88000986/README.md) | State Bank of Antler | Antler | `7a123800-1622-4040-9973-acb804abd8f9` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 100003620 State Bank of Antler — status finished, held: —
- 87001779 Crogen, Ole, Farm District — status unmatched, held: district: Crogen Farm District, 4 contributing buildings; district never forced into one footprint, tier district
