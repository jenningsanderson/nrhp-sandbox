# Nicholas County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-nicholas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 13, "finished": 3, "held": 1, "queued": 0, "unmatched": 9, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001314](00001314/README.md) | Nicholas County Bank | Summerville | `4f512671-5486-4ebc-8e0f-e18083c3f9af` | held | HELD | [{'label': 'Final', 'scores': '3.5/4.0/3.0/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [02001053](02001053/README.md) | Brown, Dr. Flavius, House | Summersville | `325842ea-bcf1-4aa2-9be5-12b12699edd4` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.5 = 3.60'}] |
| [89000185](89000185/README.md) | Nicholas County High School | Summerville | `bef1986e-87c1-4c61-806e-6ea6275f5c51` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [99001403](99001403/README.md) | Hamilton, Martin, House | Summersville | `b0435059-ecd0-42d3-8eb0-38b65c3663f9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.5 = 3.70'}] |

## Census refs without a sculpt script yet

- 01000773 Carden, James B., House — status unmatched, held: no defensible footprint: nearest candidate 487.1m score 0.0
- 01000776 Beaver Mill — status unmatched, held: no defensible footprint: nearest candidate 15.1m score 24.9
- 01000778 Downtown Richwood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002018 Carnifex Ferry State Park — status unmatched, held: site: tier S, never forced into a building footprint
- 91001014 Nicholas County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 440.8m score 0.0
- 93000615 Brock Hotel — status unmatched, held: no defensible footprint: nearest candidate 13.1m score 26.9
- 98001468 Lockwood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001474 Mason--Drennen House — status unmatched, held: no defensible footprint: nearest candidate 366.9m score 0.0
- 98001475 Halstead, Capt. John, Farm — status unmatched, held: no candidate footprint within 300m of NRHP point
