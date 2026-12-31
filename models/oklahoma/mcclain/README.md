# McClain County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-mcclain-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 2, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004399](100004399/README.md) | Harris Palace Store | Byars | `57be6cff-2426-4b3b-8a4f-5aa7f78668b7` | finished | PASS | 3.8 |
| [84003347](84003347/README.md) | McClain County Courthouse | Purcell | `77af75bf-2400-4c02-abc2-cae27088d464` | finished | PASS | 4.0 |
| [95001407](95001407/README.md) | Hotel Love | Purcell | `85734b38-1b25-4c83-8a4f-59d0e3f01964` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 03000882 US Highway 77 Bridge at Canadian River — status unmatched, held: structure: tier S, never forced into a building footprint
- 100002056 United States Post Office Purcell — status unmatched, held: no defensible footprint: nearest candidate 18.7m score 21.3
