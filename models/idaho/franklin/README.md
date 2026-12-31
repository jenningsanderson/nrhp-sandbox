# Franklin County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-franklin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 3, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001627](00001627/README.md) | Relic Hall | Franklin | `d2857e25-bfbb-4cda-855f-40d43be864de` | finished | PASS | 3.6 |
| [76000673](76000673/README.md) | Cowley, Matthias, House | Preston | `b7cbaa6e-152b-497a-b999-0d874f2a4429` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/3 = 3.0'}] |
| [87001585](87001585/README.md) | Franklin County Courthouse | Preston | `0449e750-4b70-44f2-b06c-01510411a665` | finished | PASS | 3.6 |
| [89000135](89000135/README.md) | US Post Office--Preston Main | Preston | `35ae8aad-c298-43c6-afe9-a46a513b7dba` | finished | PASS | 3.8 |
| [91001717](91001717/README.md) | Franklin Co-operative Mercantile Institution | Franklin | `d5d86134-ab17-4fa3-be85-4a475d031089` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.2'}] |

## Census refs without a sculpt script yet

- 73000684 Hatch, L. H., House — status unmatched, held: no defensible footprint: nearest candidate 174.9m score 25.0
- 73000685 Bear River Battleground — status unmatched, held: site: tier S, never forced into a building footprint
- 75000630 Oneida Stake Academy — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 91001716 Franklin City Hall — status unmatched, held: no defensible footprint: nearest candidate 10.7m score 29.3
