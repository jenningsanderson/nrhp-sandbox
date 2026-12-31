# Sharkey County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-sharkey-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003353](100003353/README.md) | Georgianna | Cary | `e82737ca-4559-489e-aaa6-5ba2ac95a57a` | held | HELD | 3.0 |
| [100009021](100009021/README.md) | Tucker House | Cary | `a903615b-0b48-450d-b517-6c4d7afda47e` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 74001065 Rolling Fork Mounds — status unmatched, held: site: tier S, never forced into a building footprint
