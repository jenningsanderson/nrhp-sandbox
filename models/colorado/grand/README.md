# Grand County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-grand-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 6 · census refs without sculpt: 16
- Index counts: `{"entries": 22, "finished": 0, "held": 6, "queued": 0, "unmatched": 16, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000490](09000490/README.md) | Little Buckaroo Ranch Barn | Grand Lake | `6173ae9c-1871-45e0-a2cf-dba68465f267` | held | HELD | 2.5 |
| [10000948](10000948/README.md) | Greenwood Lodge | Grand Lake | `9a939d40-00e6-4831-a632-8538c74c5271` | held | HELD | 2.7 |
| [74000579](74000579/README.md) | Kauffman House | Grand Lake | `0ff69a07-6d27-4588-83a9-bb6a97ffa75d` | held | HELD | 2.8 |
| [78000279](78000279/README.md) | Shadow Mountain Lookout | Grand Lake | `d156a86d-7c3e-45cb-bc5b-d4ca2f16664a` | held | HELD | 2.8 |
| [87001133](87001133/README.md) | Timber Creek Campground Comfort Station No. 247 | Estes Park | `3f09ef1c-4921-4c6d-8914-80a71f84d84c` | held | HELD | 2.3 |
| [88000709](88000709/README.md) | Cozens Ranch House | Fraser | `bfc79cd0-6488-4e11-9e05-105a9821e73b` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 05000073 East Inlet Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000124 Shadow Mountain Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000130 Tonahutu Creek Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 100002177 Byers Peak Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000491 Smith--Eslick Cottage Court — status unmatched, held: no defensible footprint: nearest candidate 299.8m score 0
- 76000218 Grand River Ditch — status unmatched, held: structure: tier S, never forced into a building footprint
- 76002292 Dutchtown — status unmatched, held: site: tier S, never forced into a building footprint
- 77000112 Holzwarth Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77001562 Lulu City Site — status unmatched, held: site: tier S, never forced into a building footprint
- 82001019 Yust, E. C., Homestead — status unmatched, held: no candidate footprint within 300m of NRHP point
- 87001130 Milner Pass Road Camp Mess Hall and House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 87001131 Timber Creek Campground Comfort Station No. 245 — status unmatched, held: no defensible footprint: nearest candidate 209.3m score 0
- 87001132 Timber Creek Campground Comfort Station No. 246 — status unmatched, held: no defensible footprint: nearest candidate 234.9m score 0
- 87001134 Timber Creek Road Camp Barn — status unmatched, held: no defensible footprint: nearest candidate 271.4m score 0
- 87001136 Timberline Cabin — status unmatched, held: no candidate footprint within 300m of NRHP point
- 93000663 Grand Lake Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
