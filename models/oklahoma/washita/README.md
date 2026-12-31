# Washita County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-washita-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [84003452](84003452/README.md) | Washita County Courthouse | Cordell | `4533f487-9366-4163-9cec-6714165e463c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [89001966](89001966/README.md) | Cordell Carnegie Public Library | Cordell | `237c8ba9-9778-402c-98b6-05a2d6bf85a6` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [94001611](94001611/README.md) | Canute Service Station | Canute | `f7445301-3da8-49ae-ae6b-d9f40193a227` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |

## Census refs without a sculpt script yet

- 98001592 New Cordell Courthouse Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
