# Oneida County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-oneida-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 3, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79000803](79000803/README.md) | Malad Second Ward Tabernacle | Malad City | `568e258a-11b9-4a66-a479-b60998ac2a29` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.2'}] |
| [79000804](79000804/README.md) | Co-Op Block and J. N. Ireland Bank | Malad City | `27e899e6-061e-4764-913a-62b4c25b9521` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}] |
| [79000805](79000805/README.md) | Evans, D. L., Sr., Bungalow | Malad City | `f9754ad3-0272-4e7e-b010-04cc53179426` | finished | PASS | [{'label': 'Final', 'scores': '3/3/4/4/4 = 3.6'}] |
| [79000806](79000806/README.md) | Jones, Jedd, House | Malad City | `23fb3c75-962a-4e02-9cd7-90f3caa70ed6` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.4'}] |
| [79000807](79000807/README.md) | United Presbyterian Church | Malad City | `87e427bd-86d6-4c07-bd50-3b4df42fc515` | finished | PASS | 3.6 |
| [87001588](87001588/README.md) | Oneida County Courthouse | Malad | `cf7b48e8-c620-45dc-b4bd-d7dabd09766b` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 100009874 American Legion Malad Post 65 — status unmatched, held: no candidate footprint within 300m of NRHP point
- 79003740 Samaria Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
