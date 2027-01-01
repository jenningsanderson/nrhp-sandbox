# Faribault County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-faribault-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 11, "finished": 0, "held": 10, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000731](77000731/README.md) | Faribault County Courthouse | Blue Earth | `1e0f7f58-d7d0-43fe-b24e-60db44bea475` | held | HELD | 2.6 |
| [80004257](80004257/README.md) | Church of the Good Shepherd--Episcopal | Blue Earth | `b4fe82a7-32f0-4b83-9dfe-bba27dfa6cf4` | held | HELD | 2.4 |
| [80004258](80004258/README.md) | Wakefield, James B., House | Blue Earth | `ba4ae3d7-5294-48d9-b26f-bbe70c93dd59` | held | HELD | 2.2 |
| [80004260](80004260/README.md) | Kremer, Peter, House | Minnesota Lake | `46b73ff0-9b9e-480e-91cf-e72956300642` | held | HELD | 2.6 |
| [80004261](80004261/README.md) | Leland, Muret N., House | Wells | `dd55ad27-15b5-4619-b457-fc4e82087176` | held | HELD | 2.4 |
| [80004262](80004262/README.md) | Walters Jail | Walters | `fd8be0bd-b51c-4ca8-be6b-591525563b38` | held | HELD | 2.0 |
| [80004264](80004264/README.md) | District No. 40 School | Wells | `a6039901-bef2-4d1a-a98a-3b6978fe79f1` | held | HELD | 2.6 |
| [80004265](80004265/README.md) | Dunn, Andrew C., House | Winnebago | `0e9d26db-cbeb-4969-af36-a0a71b11af6f` | held | HELD | 2.2 |
| [80004266](80004266/README.md) | First National Bank | Winnebago | `8dfe47a6-0ce8-4257-a418-36f120f72c5c` | held | HELD | 1.6 |
| [88002835](88002835/README.md) | Memorial Library | Blue Earth | `3a8af59a-64ed-4c49-b196-c7289c216dcf` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 80004263 Chicago, Milwaukee, St. Paul and Pacific Depot and Lunchroom — status unmatched, held: nearest 1886m2 rectangle incompatible with narrow depot; no defensible footprint
