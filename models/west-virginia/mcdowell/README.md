# McDowell County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mcdowell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 18, "finished": 6, "held": 4, "queued": 0, "unmatched": 8, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000399](05000399/README.md) | Ashland Company Store | Ashland | `2af3bf49-3a91-4be8-9c62-60e646454fd9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/4.0 = 3.40'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.70'}] |
| [100012518](100012518/README.md) | Henrietta Dismukes Hospital Nurses Home | Kimball | `74af202f-21f5-44ab-a5f6-ee372ceff359` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.0/2.5/4.0 = 2.70'}] |
| [79003256](79003256/README.md) | McDowell County Courthouse | Welch | `730c2401-55a1-4083-bc01-b7f04559c844` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [92000322](92000322/README.md) | Peerless Coal Company Store | Vivian | `67e1af0c-0ae9-4743-87c3-837c0387206c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.20'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.50'}] |
| [92000323](92000323/README.md) | Algoma Coal and Coke Company Store | Algoma | `91b6bd74-bbdb-489a-8d6b-8d600af36e1f` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/2.0/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.40'}] |
| [92000325](92000325/README.md) | Page Coal and Coke Company Store | Pageton | `fd53caae-8363-43a5-a070-97da1dd0681d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.50'}] |
| [92000326](92000326/README.md) | Pocahontas Fuel Company Store and Office Buildings | Jenkinjones | `63b6765c-9ec2-4321-9526-c13d6ddb663b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [92000329](92000329/README.md) | Carter Coal Company Store | Caretta | `99f7cb7a-d399-4ae1-ba26-153e4800f509` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/2.5/2.5/3.0 = 2.80'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.50'}] |
| [92000331](92000331/README.md) | Houston Coal Company Store | Kimball | `669f4274-9488-48ca-b005-45d625fd80c0` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.40'}] |
| [92000900](92000900/README.md) | Lincoln, John J., House | Elkhorn | `db839708-01f8-48e1-b4d7-d67096085e4e` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.5/3.0 = 2.90'}, {'label': 'Re-Judge', 'scores': 'mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.50'}] |

## Census refs without a sculpt script yet

- 92000305 Welch Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000306 Jones, James Ellwood, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 92000321 Empire Coal Company Store — status unmatched, held: no defensible footprint: nearest candidate 131.0m score 0.0
- 92000324 Pocahontas Fuel Company Store — status unmatched, held: no defensible footprint: nearest candidate 70.0m score 0.0
- 92000327 U.S. Coal and Coke Company — status unmatched, held: no defensible footprint: nearest candidate 36.8m score 3.2
- 92000328 Carter Coal Company Store — status unmatched, held: no defensible footprint: nearest candidate 23.6m score 16.4
- 92000330 Pocahontas Fuel Company Store — status unmatched, held: no defensible footprint: nearest candidate 20.1m score 19.9
- 93000227 World War Memorial — status unmatched, held: site: tier S, never forced into a building footprint
