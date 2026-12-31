# Valley County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-valley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 25 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 17
- Index counts: `{"entries": 25, "finished": 3, "held": 5, "queued": 0, "unmatched": 17, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100000905](100000905/README.md) | Payette Lakes Club | McCall | `3b6fb2cf-6518-4063-8c9c-2c487c5a82e9` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [100004675](100004675/README.md) | Johnson Flying Service Hangar | McCall | `d0c25a98-494d-46ed-8e58-5a93c4e84e94` | finished | PASS | 4.0 |
| [80001336](80001336/README.md) | Long Valley Finnish Church | Lake Fork | `8336374f-5582-4296-93e6-f370f55bca64` | finished | PASS | 3.6 |
| [80001337](80001337/README.md) | Rice Meetinghouse | McCall | `05b00353-b4c3-4ea5-8d9f-654102d77770` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [82000362](82000362/README.md) | Hill, Matt N., Homestead Barn | McCall | `1bc9168f-3c57-4aef-9292-833bbc65e447` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [82000367](82000367/README.md) | Koski, Charles, Homestead | McCall | `8ce5611c-05ed-47f8-a4fc-9878222bb036` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/3 = 3.40'}] |
| [82000368](82000368/README.md) | Laituri, Gust, Homestead | Lake Fork | `dad6b351-1d38-499c-b2b8-270e334a5c77` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/2 = 3.40'}] |
| [82000371](82000371/README.md) | Ruatsale, Matt, Homestead | Lake Fork | `1d03c317-6d4b-4450-b8f0-ca1a56873552` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |

## Census refs without a sculpt script yet

- 00000327 Big Creek Commissary — status unmatched, held: no defensible footprint: nearest candidate 164.9m score 0.0
- 82000363 Jarvi, Thomas, Homestead — status unmatched, held: no defensible footprint: nearest candidate 6.8m score 33.2
- 82000364 Johnson, John G., (Rintakangas) Homestead — status unmatched, held: no defensible footprint: nearest candidate 9.7m score 30.3
- 82000365 Johnson, John S., (Sampila) Homestead — status unmatched, held: no defensible footprint: nearest candidate 11.8m score 28.2
- 82000366 Korvola, John, Homestead — status unmatched, held: no defensible footprint: nearest candidate 30.5m score 9.5
- 82000369 Mahala, Jacob and Herman, Homestead — status unmatched, held: no defensible footprint: nearest candidate 468.2m score 0.0
- 82000370 Ojala, Herman, Homestead — status unmatched, held: no defensible footprint: nearest candidate 356.9m score 0.0
- 82000372 Wargelin, Nickolai, Homestead — status unmatched, held: no defensible footprint: nearest candidate 14.0m score 26.0
- 82001053 Maki, Jacob, Homestead — status unmatched, held: no defensible footprint: nearest candidate 28.2m score 11.8
- 82002515 Elo School — status unmatched, held: no defensible footprint: nearest candidate 490.6m score 0.0
- 85002157 Braddock Gold Mining and Milling Company Log Building and Forge Ruins — status unmatched, held: no candidate footprint within 300m of NRHP point
- 87001186 Stibnite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000680 Southern Idaho Timber Protective Association (SITPA) Buildings — status unmatched, held: no defensible footprint: nearest candidate 451.2m score 0.0
- 90000681 Southern Idaho Timber Protective Association (SITPA) Buildings — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000890 Cabin Creek Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000688 Krassel Ranger Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000416 North Fork Payette River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
