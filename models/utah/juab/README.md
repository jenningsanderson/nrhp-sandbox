# Juab County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-juab-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 21, "finished": 0, "held": 6, "queued": 0, "unmatched": 15, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78002663](78002663/README.md) | Whitmore, George Carter, Mansion | Nephi | `9a33b069-cb20-42e2-b461-eafbea613721` | held | HELD | [{'label': 'Final', 'scores': '2/2/3/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [79002497](79002497/README.md) | Booth, Edwin Robert, House | Nephi | `cabc875a-a540-455b-bbf6-de0ed1187f56` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/2/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/2/2 = 2.80'}] |
| [83004399](83004399/README.md) | Booth, Oscar M., House | Nephi | `9a24bba6-ad84-4f54-bc72-62253a933869` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/2/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/2/3 = 2.80'}] |
| [87002060](87002060/README.md) | Juab County Jail | Nephi | `78c1c446-0311-4714-94a4-1689afbe55f5` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/2/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/2/4 = 3.20'}] |
| [89001994](89001994/README.md) | US Post Office--Eureka Main | Eureka | `ce1e253f-1e62-4bfb-85ae-ddec20f086e8` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/3 = 2.60'}] |
| [89001996](89001996/README.md) | US Post Office--Nephi Main | Nephi | `1dfc8eeb-80c1-40ce-9b44-deb64cdabf74` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |

## Census refs without a sculpt script yet

- 79002514 Eureka Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79003468 Mammoth Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79003469 Eureka City Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 79003470 Knight Grain Elevator — status unmatched, held: site: tier S, never forced into a building footprint
- 79003471 Fitch Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 79003472 Tintic Smelter Site — status unmatched, held: site: tier S, never forced into a building footprint
- 79003473 Silver City Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 79003474 Diamond Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 79003475 Showers Mine and Headframe — status unmatched, held: site: tier S, never forced into a building footprint
- 79003476 Sunbeam Mine — status unmatched, held: structure: tier S, never forced into a building footprint
- 79003478 Union Pacific Railroad Depot — status unmatched, held: Union Pacific Railroad Depot (71x31 ft wood-frame, hip roof, agent bay): nearest candidate 47e2fe38 is 96.7 m away, score 0, 157.2 m2 17.8x16.2 m (wrong proportions); no candidate within 25 m or defensible by size/address. Photos PDF not digitized. Likely demolished/removed from Silver City site; do not force.
- 79003480 Grand Central Mine — status unmatched, held: Grand Central Mine: 50-ft steel A-frame headframe enclosed in steel-framed building (surface plant). Nearest candidate 0dd319e3 is 42.8 m, score 0, 85.1 m2; identity as headframe house unverifiable and no size/address convergence. Photos show derelict surface plant. No defensible footprint; do not force.
- 79003481 Centennial-Eureka Mine — status unmatched, held: structure: tier S, never forced into a building footprint
- 79003482 Eagle and Blue Bell Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 79003485 Knightsville School Foundation — status unmatched, held: site: tier S, never forced into a building footprint
