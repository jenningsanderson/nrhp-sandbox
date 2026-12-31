# Luna County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-luna-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 1, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000925](77000925/README.md) | Luna County Courthouse and Park | Deming | `dec6e0a4-49e6-43f5-b6ee-d907af919861` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.0/3.0/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [83001624](83001624/README.md) | Deming Armory | Deming | `5e82a21e-8baf-4fc6-97ba-2b7126e10f3f` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/1.5/3.0/2.5 = 2.4'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/2.5 = 3.1'}] |
| [90000139](90000139/README.md) | US Post Office--Deming Main | Deming | `b013778d-a45b-4aec-9bf8-aa6604143def` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/2.0/3.0/3.5 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |

## Census refs without a sculpt script yet

- 13000769 Downtown Deming Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001164 Village of Columbus and Camp Furlong — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002551 Mahoney Building — status unmatched, held: queued rematch: no candidates; NRHP point ~19km east of Deming, locator error
- 90000102 Field, Seaman, House — status unmatched, held: queued rematch: nearest is 2045m2 bank merged complex, wrong identity for adobe house; demolished/replaced or merged
