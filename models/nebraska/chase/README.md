# Chase County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-chase-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000767](00000767/README.md) | Balcony House | Imperial | `1ec40794-9a91-474e-b6e2-d34819777724` | finished | PASS | 3.6 |
| [08000169](08000169/README.md) | Wauneta Roller Mills | Wauneta | `ec391f6a-1b53-41c6-8123-8aa2f605b55a` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/3/3/1.5 = 2.6'}] |
| [89002222](89002222/README.md) | Chase County Courthouse | Imperial | `80267eb9-59fc-44ad-baec-d5d9db89b85e` | held | PASS | 3.6 |

## Census refs without a sculpt script yet

- 88000913 Champion Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
