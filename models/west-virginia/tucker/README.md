# Tucker County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-tucker-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 10, "finished": 5, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09001195](09001195/README.md) | Meyer, Herman August, House | Davis | `59f192b7-ce19-4b82-a99a-d605c5342a4d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [100005315](100005315/README.md) | National Bank of Davis | Davis | `635873f2-161c-4de3-aa70-4816215347d5` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.50'}] |
| [100007612](100007612/README.md) | Buxton and Landstreet Company Store | Thomas | `d54c3d75-7292-44ae-a1fb-3ed102ccbf35` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [79002602](79002602/README.md) | Cottrill Opera House | Thomas | `1d74504f-19dc-4f03-abcd-0bdc6137e268` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [84003680](84003680/README.md) | Tucker County Courthouse and Jail | Parsons | `c2ad8cdf-a264-4971-9aba-fe2fbf791377` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/2.5 = 3.40'}] |
| [96000444](96000444/README.md) | Western Maryland Depot | Parsons | `cec47d82-ebcf-414d-85e2-17baae9066d3` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.20'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.50'}] |

## Census refs without a sculpt script yet

- 01001333 St. George Academy — status unmatched, held: no defensible footprint: nearest candidate 8.6m score 31.4
- 10000579 Tucker County Bank Building — status unmatched, held: no defensible footprint: nearest candidate 188.7m score 25.0
- 11000733 Davis Coal and Coke Company Administrative Building — status unmatched, held: no defensible footprint: nearest candidate 486.0m score 0.0
- 98001072 Thomas Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
