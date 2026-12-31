# Hitchcock County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-hitchcock-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000768](02000768/README.md) | Weyl Service Station | Trenton | `e96556ec-7a79-46da-b440-dce536b0f97e` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/2 = 3.2'}] |
| [79001446](79001446/README.md) | St. Paul's Methodist Protestant Church | Culbertson | `2765b2b3-8709-483b-840e-a555bac58c77` | held | PASS | 3.7 |

## Census refs without a sculpt script yet

- 92000714 Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
