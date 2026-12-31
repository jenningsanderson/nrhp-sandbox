# Torrance County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-torrance-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 9, "finished": 1, "held": 3, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003219](100003219/README.md) | Willard Mercantile Company | Mountainair | `a17845cc-0501-4808-87fe-37c302bef093` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3/2.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [78003077](78003077/README.md) | Shaffer Hotel | Mountainair | `17046e72-a4d6-4d88-bbd6-e5e3cbc93c0f` | held | HELD | [{'label': 'Final', 'scores': '2/2/1.5/2.5/3 = 2.20'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2.5/3/3 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/3 = 2.90'}] |
| [87000651](87000651/README.md) | Mountainair Municipal Auditorium | Mountainair | `ce23ef1e-03f4-4bd6-910a-4d37edb7eca8` | finished | PASS | [{'label': 'Final', 'scores': '3/2.5/2/2/4 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [93001211](93001211/README.md) | Evans, Greene, Garage | Moriarty | `09b6dde1-f3a2-45b0-a9b2-4d648740933f` | held | HELD | [{'label': 'Final', 'scores': '2.5/1.5/1.5/2.5/3 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |

## Census refs without a sculpt script yet

- 100005733 Duran Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000497 Abo — status unmatched, held: site: tier S, never forced into a building footprint
- 66000498 Quarai — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001834 Rancho Bonito — status unmatched, held: queued rematch: nearest 28m score12 fails gate, identity not unique
- 79001561 Moriarty Eclipse Windmill — status unmatched, held: structure: tier S, never forced into a building footprint
