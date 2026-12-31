# Lafayette County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-lafayette-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 10, "finished": 2, "held": 6, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003331](100003331/README.md) | Gulf Oil Company Filling Station | Stamps | `0190812c-48f0-4e17-afde-c374e239a046` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.4'}] |
| [78000603](78000603/README.md) | King-Whatley Building | Lewisville | `c44ea7dc-0e18-4b45-932b-1c75961b98e1` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.4'}] |
| [93000085](93000085/README.md) | Lafayette County Courthouse | Lewisville | `4148c9ea-db89-4bc9-b2e5-059950118476` | finished | PASS | 4.0 |
| [96000637](96000637/README.md) | Peoples Bank and Loan Building | Lewisville | `4b4c53ad-8d13-4561-9302-4254b115420a` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.6'}] |
| [96000638](96000638/README.md) | Triplett Company Building | Lewisville | `27eb5321-5079-4c46-8006-48b20810b3d8` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.6'}] |
| [96000639](96000639/README.md) | First Methodist Church | Lewisville | `c175ffb3-b045-4662-bd6d-e27d235fb071` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/2 = 3.3'}] |
| [96000640](96000640/README.md) | First Presbyterian Church | Stamps | `65170874-2e69-4ab0-b98d-68d0f7c0263f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3.5/3.5 = 3.8'}] |
| [98000612](98000612/README.md) | Burton, P.D., House | Lewisville | `51fd1ccb-84cd-4295-b56a-7a7f95e76e8f` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/2 = 3.3'}] |

## Census refs without a sculpt script yet

- 04001500 Lafayette County Training School — status unmatched, held: no defensible footprint: nearest 65.9m2 far too small for H-shaped Rosenwald Plan 6-A school; largest candidate irregular non-H; rematch later Overture
- 77000259 Conway Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
