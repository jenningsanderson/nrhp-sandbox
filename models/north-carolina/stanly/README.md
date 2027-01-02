# Stanly County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-stanly-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 16 · index entries: 16 · sculpt scripts: 7 · canonical packaged scripts/models: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 16, "finished": 1, "held": 6, "queued": 0, "unmatched": 9, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100006453](100006453/README.md) | Hall, Julius Clegg, House and Grounds | Albemarle | `19660b01-84a3-4ada-acc3-1a12f7cce32f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/3.5 = 3.40'}] |
| [100011662](100011662/README.md) | Gladstone Academy | Misenheimer | `1f6d9379-b231-43fb-80d8-bb52c0aa8f88` | held | HELD | 2.1 |
| [10001177](10001177/README.md) | Denning, Thomas Marcellus, House | Albermarle | `bc3f2975-9b41-4007-b20c-bfb1997caf52` | held | HELD | 2.8 |
| [14000991](14000991/README.md) | Albemarle Graded School-Central Elementary School | Albemarle | `01fcbf25-f34a-47fd-a1b5-85d8810af7da` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/3.5 = 3.70'}] |
| [16000647](16000647/README.md) | Richfield Milling Company | Richfield | `7387a2ee-d567-4be8-a37a-0079f768e8d6` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/3 = 3.30'}] |
| [95000180](95000180/README.md) | Opera House--Starnes Jewelers Building | Albemarle | `75438c92-464a-4022-a0e9-540d453bf9d0` | held | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/4/3 = 3.60'}] |
| [95000190](95000190/README.md) | Snugs, Isaiah Wilson, House, and Marks House | Albemarle | `fba60030-a4a3-448c-9bbb-0f33c96314ff` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 02000275 Downtown Albemarle Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02001179 Five Points Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000266 Second Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83004000 Badin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83004001 Narrows Dam and Power Plant Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83004002 West Badin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001172 Randle House — status unmatched, held: no Overture candidates near NRHP point
- 97001612 Pee Dee Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000480 Pfeiffer Junior College Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
