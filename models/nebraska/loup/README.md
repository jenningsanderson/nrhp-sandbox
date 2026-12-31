# Loup County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-loup-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [89002039](89002039/README.md) | Pavillion Hotel | Taylor | `f87f51cc-ae71-4e52-8f0e-90227b8b8fc2` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.4'}] |

## Census refs without a sculpt script yet

- 98001565 Williams, Thomas and Mary, Homestead — status unmatched, held: 7-building homestead complex, zero candidate footprints; no defensible single footprint
