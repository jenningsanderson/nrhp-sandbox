# Hardy County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-hardy-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 25 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 25, "finished": 4, "held": 3, "queued": 0, "unmatched": 18, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000264](01000264/README.md) | VanMeter, Garrett, House | Old Fields | `ba48b8ec-1a57-4a43-8420-967ac2694a54` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/4/3 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [74002002](74002002/README.md) | Old Hardy County Courthouse | Moorefield | `41d711a5-7213-4c9d-966d-663fea6fc508` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3/3.5/2.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [78002796](78002796/README.md) | Mathias, John, House | Mathias | `d09c9957-2983-4de2-8f69-fed98d264882` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3.5/3.5/3.5 = 3.50'}] |
| [83003237](83003237/README.md) | Allen, Judge J. W. F., House | Moorefield | `971030e2-4b17-4326-a780-17d0f1c9d88f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3.5/4 = 3.90'}] |
| [85001597](85001597/README.md) | Inskeep, P. W., House | Moorefield | `e53fea8e-f139-4983-957f-6600d73268ca` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [85001599](85001599/README.md) | Westfall Place | Moorefield | `bc49c80a-b824-4c32-a047-3deff27c69aa` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [86000777](86000777/README.md) | Meadows, The | Moorefield | `e31fce56-779e-4e82-a788-bb22c82535c9` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3/4/3.5 = 3.60'}] |

## Census refs without a sculpt script yet

- 01001326 Funkhouser, Henry, Farm and Log House — status unmatched, held: no defensible footprint: nearest candidate 511.9m score 0.0
- 05001349 Lost River General Store — status unmatched, held: no defensible footprint: nearest candidate 362.7m score 0.0
- 08001237 Kotz, Francis, Farm — status unmatched, held: no candidate footprint within 300m of NRHP point
- 08001238 Switzer, Nicholas, House — status unmatched, held: no defensible footprint: nearest candidate 407.3m score 0.0
- 10001226 New Deal Resources in Lost River State Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001903 Fort Pleasant — status unmatched, held: no defensible footprint: nearest candidate 444.7m score 0.0
- 73001904 Mill Island — status unmatched, held: no defensible footprint: nearest candidate 28.8m score 11.2
- 73001905 Willows, The — status unmatched, held: no defensible footprint: nearest candidate 22.1m score 17.9
- 73001906 Willow Wall — status unmatched, held: no defensible footprint: nearest candidate 506.5m score 0.0
- 74002001 Lee, Lighthorse Harry, Cabin — status unmatched, held: no defensible footprint: nearest candidate 517.0m score 0.0
- 79002578 Maslin, Thomas, House — status unmatched, held: no defensible footprint: nearest candidate 10.4m score 29.6
- 79002579 Old Stone Tavern — status unmatched, held: no defensible footprint: nearest candidate 13.7m score 26.3
- 85001594 Buena Vista Farms — status unmatched, held: no defensible footprint: nearest candidate 24.2m score 15.8
- 85001596 Hickory Hill — status unmatched, held: no defensible footprint: nearest candidate 15.0m score 25.0
- 85001598 Oakland Hall — status unmatched, held: no defensible footprint: nearest candidate 437.9m score 0.0
- 85001600 Wilson-Kuykendall Farm — status unmatched, held: no defensible footprint: nearest candidate 20.0m score 20.0
- 86000774 Moorefield Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001471 Stump Family Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
