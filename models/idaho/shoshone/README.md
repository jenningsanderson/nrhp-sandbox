# Shoshone County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-shoshone-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 26, "finished": 5, "held": 6, "queued": 0, "unmatched": 15, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007007](100007007/README.md) | Miner's Hat | Kellogg | `2f03e509-67fa-4360-9ab1-0d82644af280` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.20'}] |
| [76000681](76000681/README.md) | Northern Pacific Railway Depot | Wallace | `061ab259-27f9-420c-bb42-04dc1b78c832` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [78001098](78001098/README.md) | Murray Courthouse | Murray | `d8b241b3-36ca-4df4-8f73-416a297fb883` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |
| [81000209](81000209/README.md) | Wallace Carnegie Library | Wallace | `9d27c48d-3ed1-4706-9d7b-4f7b2ba8b1ec` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [82000361](82000361/README.md) | Pine Creek Baptist Church | Pinehurst | `aaf43574-894e-4fb4-9e67-434ff777ed7d` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |
| [84001142](84001142/README.md) | Avery Depot | Avery | `22d7d3e0-6c3b-4e27-a977-1a3d215eb8e0` | finished | PASS | 3.6 |
| [86002151](86002151/README.md) | Red Ives Ranger Station | Avery | `4bf575b7-bff9-455a-b1f2-b0d521d1b54b` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}] |
| [87000774](87000774/README.md) | Murray Masonic Hall | Murray | `66791db1-8a18-4307-a75e-8bc31704b2aa` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [89000137](89000137/README.md) | US Post Office--Wallace Main | Wallace | `dc344914-c364-49ef-8a9c-d3b78a2967f1` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [89002118](89002118/README.md) | US Post Office--Kellogg Main | Kellogg | `ce5049bf-b7e8-43fa-b9a9-4b3a76fa0caf` | finished | PASS | 3.8 |
| [99000419](99000419/README.md) | St. Andrew's Episcopal Church | Mullan | `484ce39f-f414-4f5c-aecf-f089dbb3700e` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00001269 Chicago, Milwaukee, St. Paul and Pacific Railroad Company Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007006 Kellogg Boy Scout Cabin — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 100012276 Nine Mile Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 74000748 Avery Ranger Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000809 Wallace Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001334 Feehan, John C., House — status unmatched, held: no defensible footprint: nearest candidate 64.0m score 0.0
- 81000208 Magee Ranger Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000289 Wallace Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84001160 Bullion Tunnel — status unmatched, held: structure: tier S, never forced into a building footprint
- 84001174 Cedar Snags — status unmatched, held: site: tier S, never forced into a building footprint
- 84001175 Grand Forks — status unmatched, held: site: tier S, never forced into a building footprint
- 84001177 Halm Creek, Bean Creek Fire — status unmatched, held: site: tier S, never forced into a building footprint
- 84001178 Mallard Peak Lookout — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84001179 Pulaski, Edward, Tunnel and Placer Creek Escape Route — status unmatched, held: site: tier S, never forced into a building footprint
- 84001180 Wallace 1910 Fire Memorial — status unmatched, held: object: tier S, never forced into a building footprint
