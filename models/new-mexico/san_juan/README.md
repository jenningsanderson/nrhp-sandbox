# San Juan County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-san_juan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 21, "finished": 4, "held": 4, "queued": 0, "unmatched": 13, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000773](13000773/README.md) | Pond, Florence and John R., House | La Plata | `3276e5aa-e474-4e7e-991d-43e158d40757` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/4/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/4/2.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/4/2.5 = 3.30'}] |
| [85000323](85000323/README.md) | American Hotel | Aztec | `0611a431-97ed-4f38-b1ce-0d735012d5cc` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3/4/2.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [85000324](85000324/README.md) | Austin-McDonald House | Aztec | `a0e09db6-9408-4fa0-8aaa-f1c3af6eda75` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [85000325](85000325/README.md) | Aztec Motor Company Building | Aztec | `f38dfd24-c136-49b0-b0e9-8035d96f96a2` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3/4/3 = 3.50'}] |
| [85000326](85000326/README.md) | Ball, D. C., House | Aztec | `58d4bc5f-65a4-4dce-b0bc-bbac16f043d5` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [85000331](85000331/README.md) | Denver and Rio Grande Western Railway Depot | Aztec | `5a943929-b690-4c3c-ab32-da2027549d89` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |
| [85000334](85000334/README.md) | McCoy-Maddox House | Aztec | `677aef89-69b3-4fac-ae99-64b499cfc057` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/2.5/4/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/4/3.5 = 3.50'}] |
| [96001041](96001041/README.md) | Aztec Ruins Administration Building--Museum | Aztec | `1a4ebc82-7aa0-471a-b513-742cfabe96e4` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.5/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |

## Census refs without a sculpt script yet

- 02001551 Farmington Historic Downtown Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000484 Aztec Ruins National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000321 Aztec Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000322 Abrams, H. D., House — status unmatched, held: queued rematch: nearest is Blake's Lotaburger replacement rejected; rest 278m+; nomination not digitized
- 85000327 Building at 500 White Avenue — status unmatched, held: queued rematch: nearest Shell 28.2m/Aztec Restaurant 34m wrong-name commercial >25m
- 85000328 Building at 202 Park Avenue — status unmatched, held: queued rematch: nearest 232.8m no footprint near point
- 85000329 Church Avenue-Lovers Lane Historic Ditrict — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000330 Daws-Keys House — status unmatched, held: queued rematch: nearest Pizza Hut 16.9m rejected; rest 256m+
- 85000332 Engleman-Thomas Building — status unmatched, held: queued rematch: nearest 908m2 merged block 56.9m score0 no proof; rematch
- 85000333 McCoy, Harvey, House — status unmatched, held: queued rematch: nearest 236.4m
- 85000335 McGee House — status unmatched, held: queued rematch: nearest 30m2 fragment rejected by size; rest 277m+
- 87001116 Lower Animas Ditch — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000740 San Juan River Bridge at Shiprock — status unmatched, held: structure: tier S, never forced into a building footprint
