# McKinley County, New Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-mckinley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 25 · sculpt scripts: 17 · census refs without sculpt: 8
- Index counts: `{"entries": 25, "finished": 4, "held": 13, "queued": 0, "unmatched": 8, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [16000389](16000389/README.md) | 201-203 W Coal Ave | Gallup | `4c3eb078-a57c-4b10-b34b-7081eeef6f95` | held | HELD | 3.0 |
| [87000879](87000879/README.md) | McKinley County Courthouse | Gallup | `4be5cb08-0bdf-4db7-a8b3-3b9c2ac95eed` | held | HELD | 2.9 |
| [87002212](87002212/README.md) | White Cafe | Gallup | `95ea333f-9dfd-4c30-b091-635ff2261286` | held | HELD | 2.9 |
| [87002215](87002215/README.md) | Rex Hotel | Gallup | `e7ffeedc-7789-41f0-9b4c-60d6a038fb10` | finished | PASS | 3.5 |
| [87002216](87002216/README.md) | Palace Hotel | Gallup | `7209c8f7-6bae-4f58-a1e6-45c72ad1bad8` | held | HELD | 3.1 |
| [87002217](87002217/README.md) | Grand Hotel | Gallup | `cd08b2a5-1302-4cba-8bd8-7a257137fe8f` | finished | PASS | 3.6 |
| [87002218](87002218/README.md) | Drake Hotel | Gallup | `9ca2dd4f-968c-4e18-81d0-b3b30713af95` | held | HELD | 3.4 |
| [87002219](87002219/README.md) | Harvey Hotel | Gallup | `2992609b-b819-4525-bce7-359d0542970d` | held | HELD | 3.3 |
| [87002221](87002221/README.md) | El Morro Theater | Gallup | `f8f60847-74a4-4ead-8968-00e64ea3fbc4` | held | PASS | 3.5 |
| [87002222](87002222/README.md) | El Rancho Hotel | Gallup | `f9c6c2bd-33e4-4bd6-b238-4277c1ed6325` | held | HELD | 3.3 |
| [87002223](87002223/README.md) | Chief Theater | Gallup | `ab9fc577-7521-4915-ba38-2b50b55c5ef7` | finished | PASS | 3.5 |
| [87002225](87002225/README.md) | Lebanon Lodge No. 22 | Gallup | `195ff525-1a17-4303-9a0d-fd0f88ab8cf2` | held | HELD | 3.4 |
| [87002226](87002226/README.md) | Cotton, C. N., Warehouse | Gallup | `d21a3468-2fb7-4aa5-9951-47d1d57462e8` | held | HELD | 2.9 |
| [87002228](87002228/README.md) | US Post Office | Gallup | `0d941371-b817-485c-bc30-00c095b566b2` | held | HELD | 3.4 |
| [92001819](92001819/README.md) | Vogt, Evon Zartman, Ranch House | Ramah | `d160bc3a-5715-4647-b447-4d0fe8828834` | held | HELD | 3.3 |
| [93001212](93001212/README.md) | Herman's, Roy T., Garage and Service Station | Thoreau | `8d372dd0-35a1-474c-bced-64aa24554d87` | finished | PASS | 3.5 |
| [98000051](98000051/README.md) | Redwood Lodge | Gallup | `1cb848ed-a4a8-4e65-b950-64660979b210` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 03000488 Southwestern Range and Sheep Breeding Laboratory Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000153 Cousins Bros. Trading Post — status unmatched, held: queued rematch: nearest 172.6m all score 0
- 11000475 Borrego Pass Trading Post Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75002066 Halona Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003076 Fort Wingate Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001079 Ashcroft--Merrill Historic District — status unmatched, held: queued rematch: district-like, nearest 30.2m score 9.8
- 93001209 State Maintained Route 66--Manuelito to the Arizona Border — status unmatched, held: structure: tier S, never forced into a building footprint
- 97001397 Route 66, State maintained from Iyanbito to Rehobeth — status unmatched, held: structure: tier S, never forced into a building footprint
