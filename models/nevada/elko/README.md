# Elko County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-elko-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 3, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000727](04000727/README.md) | Midas Schoolhouse | Midas | `896f2838-b1f6-4556-85b2-83bec74840fb` | held | HELD | [{'label': 'Final', 'scores': '3/4/2/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/2 = 3.20'}] |
| [100009943](100009943/README.md) | El Rancho Hotel and Casino | Wells | `846a4b8a-86fd-4501-b5d4-baa4adfc7c66` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/5 = 3.80'}] |
| [90000133](90000133/README.md) | US Post Office--Elko Main | Elko | `7f8c9d32-fbeb-433d-a25b-188ce2997e8e` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [92001187](92001187/README.md) | Gold Creek Ranger Station | Mountain City | `4b5c92ec-babd-40f6-818a-78b9740221c5` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [92001259](92001259/README.md) | Elko County Courthouse | Elko | `7e455314-1a51-4436-bc04-1116ce7a48a2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/5 = 3.80'}] |

## Census refs without a sculpt script yet

- 07000553 Lamoille Organization Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001110 Ruby Valley Pony Express Station — status unmatched, held: no defensible footprint: nearest candidate 36.2m named Sinclair, score 3.8, rejected
