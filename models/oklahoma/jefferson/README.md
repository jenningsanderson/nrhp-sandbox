# Jefferson County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-jefferson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000173](02000173/README.md) | Rock Island Passenger Station | Waurika | `ec4c1a05-2575-4aae-bc98-3d0ac96a47ec` | held | HELD | 3.4 |
| [02000175](02000175/README.md) | First Presbyterian Church | Waurika | `cb25c05e-7067-47d9-9a0f-f44b12b39e88` | held | HELD | 2.6 |
| [84003065](84003065/README.md) | Jefferson County Courthouse | Waurika | `c391056c-2972-4630-8a46-5491a31fde48` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 09000977 Irving Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 259.6m score 0.0
