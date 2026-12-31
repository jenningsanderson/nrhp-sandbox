# Adams County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-adams-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002977](85002977/README.md) | Adams County Courthouse | Hettinger | `cdfeaeee-a3ea-490e-b38f-89cb22948df1` | held | HELD | 3.4 |
| [89001751](89001751/README.md) | US Post Office--Hettinger | Hettinger | `942e631c-499c-4928-9c18-c1e3b7d61cce` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 97000168 Cedar Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
