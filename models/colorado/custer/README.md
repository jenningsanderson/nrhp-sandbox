# Custer County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-custer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 6 · census refs without sculpt: 4
- Index counts: `{"entries": 10, "finished": 0, "held": 6, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000860](08000860/README.md) | Wetmore Post Office | Wetmore | `21f3f185-639c-4a28-9845-8b6b5106100f` | held | HELD | 3.0 |
| [100006742](100006742/README.md) | Holdsworth House-Aspenholme-Pines Lodge | Westcliffe | `7b562361-1428-461e-bc9e-378b8235ec66` | held | HELD | 2.7 |
| [78000838](78000838/README.md) | Hope Lutheran Church | Westcliffe | `b5e753c9-6cc7-4806-9458-21fbeabf6851` | held | HELD | 2.6 |
| [87001288](87001288/README.md) | National Hotel--Wolff Building | Westcliffe | `6dcf03bf-0724-4af4-b2ee-fae75940a6ac` | held | HELD | 2.9 |
| [92001846](92001846/README.md) | Westcliffe Jail | Westcliffe | `c49aaa6d-71da-46b3-acb1-869524d37431` | held | HELD | 2.1 |
| [93000413](93000413/README.md) | Willows School | Westcliffe | `7b128a20-1e43-49ad-ba37-f804f6373d06` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 89000999 Westcliff School — status unmatched, held: no defensible footprint: nearest candidate 14.7m score 25.3
- 90001791 Mingus Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000046 Kennicott Cabin — status unmatched, held: no defensible footprint: nearest candidate 30.9m score 9.1
- 98000568 Beckwith Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
