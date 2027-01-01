# San Juan County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-san_juan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 23, "finished": 2, "held": 6, "queued": 0, "unmatched": 15, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001042](02001042/README.md) | St. Christopher's Episcopal Mission | Bluff | `6aa52e4c-9a50-4e13-a658-aadd83114b82` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2.5/2.5 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [03000154](03000154/README.md) | Jones, Frederick Issac and Mary M., House | Monticello | `f88d4080-4b48-45e3-976d-813e38a969b2` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [100009283](100009283/README.md) | Natural Bridges National Monument Visitor Center | Natural Bridges NM | `1fff4629-5863-45a0-b753-3bfc300315ae` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3/5 = 3.80'}] |
| [80003939](80003939/README.md) | Oljato Trading Post | Blanding | `ae67de52-b7e6-4bc0-b0b0-dbbd5b775536` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/3.5/2.5 = 2.80'}] |
| [80003941](80003941/README.md) | Goulding's Trading Post | Gouldings | `755c33bc-b652-4ee7-a64c-2d9f09ee9660` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3/2.5/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [83003181](83003181/README.md) | Redd, Lemuel H., Jr., House | Bluff | `3830f556-6185-4b21-b073-c9e943692713` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/2.5/2.5/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [83003182](83003182/README.md) | Scorup, John Albert, House | Bluff | `81e94937-beb0-4b79-a3a4-532d10cb3d64` | held | HELD | [{'label': 'Final', 'scores': '4/2.5/3.5/2.5/4.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/2.5/3.5/3.5/4 = 3.50'}] |
| [85003390](85003390/README.md) | Adams, Joseph Frederick, House | Bluff | `ab4fe966-16ae-444e-8122-5da3822cdebb` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/2.5/4.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3.5/4.5 = 3.40'}] |

## Census refs without a sculpt script yet

- 09001108 Neck and Cabin Springs Grazing Area — status unmatched, held: Neck and Cabin Springs Grazing Area: grazing-area complex in Canyonlands with polygon but zero building candidates; no single defensible building footprint.
- 100006063 Navajo Mountain Day School and Community Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000853 Edge of Cedars Indian Ruin — status unmatched, held: site: tier S, never forced into a building footprint
- 76001833 Indian Creek State Park — status unmatched, held: site: tier S, never forced into a building footprint
- 82004155 Nielson, Jens, House — status unmatched, held: Jens Nielson House (T-plan stone, Bluff): nearest candidates are thin 68/119 m2 strips 36-38 m away and a 409 m2 block 61 m away, none size/shape-convergent with the 1.5-story T-plan stone house in Section 7/photos; no defensible footprint.
- 83003180 Decker, James Bean, House — status unmatched, held: Decker House (large two-story cross-wing, Bluff): two plausible house-sized candidates on opposite sides of the point (149 m2 at 27.4 m N, 171 m2 at 36.5 m SE), neither <=25 m nor score>=34, no name/address/size convergence to choose between them; no defensible footprint.
- 88001166 Owachomo Bridge Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001232 Lost Canyon Cowboy Camp — status unmatched, held: site: tier S, never forced into a building footprint
- 88001233 Cave Springs Cowboy Camp — status unmatched, held: site: tier S, never forced into a building footprint
- 88001236 Murphy Trail and Bridge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001248 Julien Inscription — status unmatched, held: site: tier S, never forced into a building footprint
- 88001252 Kirk's Cabin Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000785 Hyland Hotel — status unmatched, held: Hyland Hotel (56x42 ft stone/shingle bungalow, NE corner 100 W/100 S Monticello): nearest candidate is named Monticello Fire Department (724 m2, rejected); next 192 m2 at 26.0 m and 250 m2 at 46 m are orientation/size-mismatched vs documented 17.1x12.8 m plan; no defensible footprint.
- 95001273 Bluff Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000164 Swallow's Nest — status unmatched, held: Swallow's Nest (small sandstone cabin, Blanding): nearest candidates 65.7/68.1 m, 161/143 m2, far larger than the small stone cabin in photos and score 0; no defensible footprint.
