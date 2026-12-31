# Carson City County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-carson_city-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 43 · sculpt scripts: 27 · packages built: 27 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 43, "finished": 8, "held": 19, "queued": 0, "unmatched": 16, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75002126](75002126/README.md) | Nevada State Capitol | Carson City | `00d333ca-e5c0-4c7f-b08e-e1af62df1ef0` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/5 = 3.90'}] |
| [75002127](75002127/README.md) | U.S. Mint | Carson City | `a9897b9f-0b73-4ce8-8c61-7fe45fa63ee2` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/4/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/3.5 = 3.40'}] |
| [75002128](75002128/README.md) | Nye, Gov. James W., Mansion | Carson City | `8903084b-fe4b-470d-9c85-e60db0dd29d9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/3 = 3.30'}] |
| [75002129](75002129/README.md) | Rinckel Mansion | Carson City | `82702bb6-934f-483e-b329-c68c4dcb9e4f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [76002242](76002242/README.md) | Governor's Mansion | Carson City | `923cd61c-f871-4c00-9ef6-52dee2413b90` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/3/4/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [78003075](78003075/README.md) | Meder, Lew M., House | Carson City | `f6e152e8-bac2-41b0-bcfa-0159b2edac2b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3 = 3.20'}] |
| [78003210](78003210/README.md) | Carson Brewing Company | Carson City | `0fd5e41b-01e0-4bb1-8cbe-86f562dea350` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3/3.5/2 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2 = 3.00'}] |
| [78003211](78003211/README.md) | Lakeview House | Carson City | `6fe8f356-0bc0-4526-a6dc-ab926fb56db6` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '2.5/3/3/3.5/3 = 3.00'}] |
| [78003212](78003212/README.md) | Nevada State Printing Office | Carson City | `4d7f68c5-54ca-43fa-a0cd-1c887301cc84` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/4/2 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2 = 3.10'}] |
| [78003213](78003213/README.md) | Foreman--Roberts, House | Carson City | `ad24ca95-9664-4d5d-88d8-905bb933118d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [78003215](78003215/README.md) | St. Peter's Episcopal Church | Carson City | `50dfb49a-20a2-445d-87d9-0df23806d8bb` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3.5 = 3.30'}] |
| [79003436](79003436/README.md) | Sadler, Gov. Reinhold, House | Carson City | `70a3cf8d-0dbb-48ac-ae8b-f238742696b3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3 = 3.20'}] |
| [79003437](79003437/README.md) | Ormsby-Rosser House | Carson City | `81ae5b28-4d3c-4a9e-b39c-ee1bc24484f8` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/4 = 3.50'}] |
| [79003438](79003438/README.md) | Sears--Ferris House | Carson City | `151df33c-fae1-4bdb-a95f-a3c605295349` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3.5/3.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3.5 = 3.30'}] |
| [79003439](79003439/README.md) | Clemens, Orion, House | Carson City | `5e53d8c2-d98c-4c7d-8352-ce1e380d060d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}] |
| [79003440](79003440/README.md) | Carson City Post Office | Carson City | `499dcce5-42ac-497a-9b06-fda3dfde5209` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/4/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3 = 3.20'}] |
| [80004483](80004483/README.md) | Bank Saloon | Carson City | `55711280-9b6e-401e-ae15-66f3a8a0ea33` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82003209](82003209/README.md) | St. Charles-Muller's Hotel | Carson City | `6e9d482d-6107-403e-ab5c-cec7fad0a547` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [85001602](85001602/README.md) | Spence, William, House | Carson City | `dbd605d3-8df5-4f09-97e0-181aba7c86ac` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/3.5/3 = 3.50'}] |
| [85002407](85002407/README.md) | Leport-Toupin House | Carson City | `5d7881d7-95ca-4db4-b23d-a42064e8bcc0` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [85002408](85002408/README.md) | Smaill, David, House | Carson City | `e4226461-3b74-44bf-815b-b87e7cacd33a` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.5/2.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3/2.5 = 3.00'}] |
| [87000501](87000501/README.md) | Curry, Abraham, House | Carson City | `d9750916-ed15-4082-8b7c-c8b95b9b24eb` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/4/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [90000912](90000912/README.md) | Carson City Civic Auditorium | Carson City | `59e2131a-b8bb-4550-93b0-90542ffd58b4` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [93000682](93000682/README.md) | Olcovich--Meyers House | Carson City | `11d56921-1d01-45cb-b01f-811288ac13ae` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.5 = 3.70'}] |
| [94000553](94000553/README.md) | Dat So La Lee House | Carson City | `f270ea27-05a7-4771-8618-ea8cecedc5c0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [97001302](97001302/README.md) | Belknap House | Carson City | `8b65ed74-bcf5-4b91-9780-cb5889eee53f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [99000700](99000700/README.md) | Adams House | Carson City | `020d4095-3257-4e10-a8d6-6c33ff42d7b7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/3.5 = 3.40'}] |

## Census refs without a sculpt script yet

- 04001198 Virginia and Truckee Railway Locomotive #27 — status unmatched, held: structure: tier S, never forced into a building footprint
- 05000968 McKeen Motor Car #70 — status unmatched, held: structure: tier S, never forced into a building footprint
- 11000785 West Side Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000320 Nevada State Prison — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73002245 Virginia and Truckee RR. Engines No. 18, The Dayton; and No. 22, The Inyo — status unmatched, held: structure: tier S, never forced into a building footprint
- 76002243 Raycraft Ranch — status unmatched, held: no defensible footprint: nearest candidate 547.9m score 30.0
- 78003214 Second Railroad Car No. 21 — status unmatched, held: structure: tier S, never forced into a building footprint
- 80004274 Brougher Mansion — status unmatched, held: no defensible footprint: nearest candidate 6.2m score 33.8
- 81000702 Glenbrook, The — status unmatched, held: structure: tier S, never forced into a building footprint
- 84002070 Wabuska Railroad Station — status unmatched, held: no defensible footprint: nearest candidate 311.3m score 15.0
- 85002432 Stewart Indian School — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001655 Cavell, Dr. William Henry, House — status unmatched, held: no defensible footprint: nearest candidate 0.5m score 39.5
- 87000714 Kitzmeyer Furniture Factory — status unmatched, held: no defensible footprint: nearest candidate 5.4m score 34.6
- 87001625 Carson City Public Buildings — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 119.0
- 94001472 Sanford, George L., House — status unmatched, held: no defensible footprint: nearest candidate 502.0m score 0.0
- 98001208 Virginia and Truckee Railroad Depot--Carson City — status unmatched, held: no defensible footprint: nearest candidate 30.4m score 9.6
