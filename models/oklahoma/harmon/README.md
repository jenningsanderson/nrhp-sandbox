# Harmon County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-harmon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 4 · census refs without sculpt: 0
- Index counts: `{"entries": 4, "finished": 1, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001264](07001264/README.md) | Gould Community Building | Gould | `58f46a6a-4f13-4576-85a0-01c92e6be906` | held | PASS | 3.6 |
| [07001267](07001267/README.md) | Hollis City Hall and Jail | Hollis | `7a9495ce-76a1-4270-a186-1645a2473df4` | held | HELD | 3.0 |
| [09000215](09000215/README.md) | United States Post Office Hollis | Hollis | `e81cddb2-e70e-4bcc-9ac6-3d6922ebe08a` | finished | PASS | 3.6 |
| [84003031](84003031/README.md) | Harmon County Courthouse | Hollis | `6afdcdd7-2f43-443c-a185-09fa52d1d450` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

