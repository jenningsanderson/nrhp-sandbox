# Nelson County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-nelson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 6, "finished": 1, "held": 4, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001743](100001743/README.md) | Episcopal Church of the Good Shepard-Lakota | Lakota | `e23ee03f-6810-416f-a0fb-dd710e7d7e29` | held | HELD | 3.1 |
| [10000366](10000366/README.md) | Old Settler's Pavilion | Pekin | `1b7b8ae9-fe63-4a8c-9e40-1d26601e63a7` | held | HELD | 3.3 |
| [100010902](100010902/README.md) | Ophaug, Nels, Barn | McVille | `f9871d1a-678b-4b7c-80b3-0e7422886e73` | held | HELD | 3.3 |
| [100012309](100012309/README.md) | Petersburg Auditorium | Petersburg | `b51acd16-562a-4661-954f-6c45f8e60cbc` | held | HELD | 2.8 |
| [91001467](91001467/README.md) | Tofthagen Library Museum | Lakota | `94e3c3a3-b7c1-42bd-b967-3acca2b5389f` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 97000185 Nesheim Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Nesheim Bridge)
