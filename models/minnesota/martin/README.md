# Martin County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-martin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 3, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000403](08000403/README.md) | United States Post Office, Fairmont | Fairmont | `312140e4-ca17-4621-8bef-4e6b93daf5f3` | finished | PASS | 4.0 |
| [100007072](100007072/README.md) | Sherburn Community Building | Sherburn | `4f031d43-ecf0-492a-b2d1-f0008f2aa5ab` | finished | PASS | 3.6 |
| [75000994](75000994/README.md) | Wohlheter, George, House | Fairmont | `ef009cf5-8838-4533-a534-5e95f0b7ec6e` | held | HELD | 2.8 |
| [77000755](77000755/README.md) | Martin County Courthouse | Fairmont | `781a09ed-f8e3-4ab5-886c-24a9a4ce9f5c` | held | HELD | 3.3 |
| [80004530](80004530/README.md) | Fairmont Opera House | Fairmont | `c78ecac4-878c-42cd-98cb-5a8919780c55` | held | HELD | 3.3 |
| [88000594](88000594/README.md) | First Church of Christ Scientist | Fairmont | `08b25944-0fc3-4363-92d5-edd0bd2ec9dd` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 87001303 Sherburn Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000616 Chubb, Orville P. and Sarah, House — status unmatched, held: no defensible footprint: nearest candidate 29.3m score 10.7
