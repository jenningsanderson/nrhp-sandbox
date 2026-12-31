# Custer County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-custer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 33 · sculpt scripts: 23 · packages built: 23 · package failures: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 33, "finished": 2, "held": 21, "queued": 0, "unmatched": 10, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001301](80001301/README.md) | Building at 247 Pleasant Avenue | Challis | `8f440167-82cb-4f90-94b2-5cc7bdbdd05e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001302](80001302/README.md) | Bux's Place | Challis | `f618b9f7-0c93-4251-90f6-2dfcf312e245` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [80001304](80001304/README.md) | Challis Cold Storage | Challis | `de244e3a-1b00-424f-9051-f8634bd94b30` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/4/2 = 3.40'}] |
| [80001306](80001306/README.md) | Chivers, Bill, House | Challis | `873eda59-8be9-4977-a557-b6362f6d39d1` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001308](80001308/README.md) | Chivers, Thomas, House | Challis | `b7d5effa-f7e2-46e8-99c9-294169fd03af` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}] |
| [80001309](80001309/README.md) | Custer County Jail | Challis | `a3f42e90-67b7-448c-ac6a-b2d3bc1b640f` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |
| [80001310](80001310/README.md) | False-Front Commercial Building | Challis | `79bfe505-dc18-404a-a71e-60fb3f49dd5f` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}, {'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [80001311](80001311/README.md) | Hosford, Emmett, House | Challis | `f530c7b9-e5d7-4e7a-936e-2eab0cdbc955` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [80001312](80001312/README.md) | I.O.O.F. Hall | Challis | `396a640f-7479-4071-8cc9-753779bdeb18` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001313](80001313/README.md) | McKendrick House | Challis | `61c739ae-c81c-4371-b8fd-17f29ae95659` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [80001315](80001315/README.md) | Peck, Bill, House | Challis | `4ffab3da-2e11-4ca8-af43-0a17a53fe38f` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}, {'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [80001316](80001316/README.md) | Penwell House | Challis | `75ad3086-5f65-434e-9462-e19807ba5ade` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/2 = 2.60'}, {'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001318](80001318/README.md) | Smith, Henry, House | Challis | `1c50b9b6-2d59-42de-84c8-d13be9e678d1` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [80001319](80001319/README.md) | Stone Building | Challis | `7a857470-158a-4d54-a84a-49dc5952e2b4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |
| [80001320](80001320/README.md) | Stone and Log Building | Challis | `f3b6fb8e-5531-4c93-bc84-652eaa980b82` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001321](80001321/README.md) | Twin Peaks Sports | Challis | `87d384c7-5e33-4a16-8721-7d0c84b7a321` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001322](80001322/README.md) | Wilkinson, Clyde, House | Challis | `90ee3f01-bdc4-412e-9322-8df1ebb1279e` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [80004551](80004551/README.md) | Buster Meat Market | Challis | `b7225752-cc81-402c-b145-ae9de9a5f644` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |
| [82000336](82000336/README.md) | Mackay Episcopal Church | Mackay | `bde30357-fcf0-4530-8bd2-8f09db2a0c2f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [82001885](82001885/README.md) | Stanley Ranger Station | Stanley | `c6e4b5d1-f48b-4723-9702-eb73f516de86` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.5/3.5 = 2.90'}, {'label': 'Final', 'scores': '2.5/3/3/3.5/3.5 = 3.10'}] |
| [84001118](84001118/README.md) | Mackay Methodist Episcopal Church | Mackay | `cc3f8c21-14bb-4119-93c5-322c1d04c865` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/2.5/3.5/2.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [86000754](86000754/README.md) | Day, Ivan W., House | Stanley | `ef7bac29-83fe-436c-87e7-421a3188c214` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2.5/2.5 = 2.20'}, {'label': 'Final', 'scores': '2.5/3.5/3/3/2.5 = 2.90'}] |
| [95000667](95000667/README.md) | Niece Brothers' Store | Stanley | `e3a5a13d-f558-4340-a1ef-274467a1975e` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/2.5 = 2.80'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |

## Census refs without a sculpt script yet

- 05001601 Idaho Mining and Smelter Company Store — status unmatched, held: no defensible footprint: nearest candidate 267.9m score 0.0
- 100006663 Yankee Fork Gold Dredge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000671 Bayhorse — status unmatched, held: no candidate footprint within 300m of NRHP point
- 80001300 Board-and-Batten Commercial Building — status unmatched, held: no defensible footprint: nearest candidate 5.4m score 34.6
- 80001303 Challis Brewery Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001305 Challis High School — status unmatched, held: no defensible footprint: nearest candidate 5.9m score 34.1
- 80001307 Chivers, Thomas, Cellar — status unmatched, held: no defensible footprint: nearest candidate 312.9m score 15.0
- 80001314 Old Challis Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001317 Rowles, Donaldson, House — status unmatched, held: no defensible footprint: nearest candidate 460.4m score 0.0
- 94001451 Idaho Rocky Mountain Club — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
