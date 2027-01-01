# Becker County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-becker-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 1, "held": 4, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000748](01000748/README.md) | Holmes Block | Detroit Lakes | `bad8e896-1d66-4980-a912-3f1765e28c35` | held | HELD | 2.6 |
| [88002833](88002833/README.md) | Northern Pacific Passenger Depot | Detroit Lakes | `30d090b8-8ae8-41a7-8957-c846f0a4d65e` | finished | PASS | 3.5 |
| [88003005](88003005/README.md) | Sargent, Homer E., House | Detroit Lakes | `1ee46c7f-ac59-4a0a-afca-5c328cd70189` | held | HELD | 3.1 |
| [89000138](89000138/README.md) | Edgewater Beach Cottages | Detroit Lakes | `67eb95c8-2fb6-4e77-8eae-18d74df80580` | held | HELD | 3.0 |
| [99000774](99000774/README.md) | Graystone Hotel | Detroit Lakes | `bad8e896-1d66-4980-a912-3f1765e28c35` | held | HELD | — |

## Census refs without a sculpt script yet

- 08000466 Detroit Lakes City Park — status unmatched, held: site: tier S, never forced into a building footprint
- 76001045 Detroit Lakes Carnegie Library — status unmatched, held: unmatched wrong-point: NRHP point ~1km east of extant library at 1000 Washington Ave; needs rematch at corrected point, no candidate covers real building
