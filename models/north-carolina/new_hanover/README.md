# New Hanover County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-new_hanover-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 26 · index entries: 26 · sculpt scripts: 7 · canonical packaged scripts/models: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 19
- Index counts: `{"entries": 26, "finished": 4, "held": 3, "queued": 0, "unmatched": 19, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [70000464](70000464/README.md) | City Hall/Thalian Hall | Wilmington | `7fae727d-7fef-4808-beee-1c4a81c5ab42` | held | HELD | 2.8 |
| [74001363](74001363/README.md) | Federal Building and Courthouse | Wilmington | `1654c68c-c68b-4e02-8b98-74251c2dd868` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/3.5 = 3.7'}] |
| [86002879](86002879/README.md) | Mount Lebanon Chapel and Cemetery | Wrightsville Beach | `cada7c91-ef9e-4826-b055-8c270e36c319` | held | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.5'}] |
| [87001181](87001181/README.md) | Bradley--Latimer Summer House | Wrightsville Beach | `0571f2db-1af0-48f1-9c33-dc73a0a4bda9` | finished | PASS | 3.5 |
| [89000944](89000944/README.md) | Walker, James, Nursing School Quarters | Wilmington | `b2c44ba9-72ce-4645-beca-073495804ab6` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.0/4.0/4.0 = 3.7'}] |
| [97000256](97000256/README.md) | Joy Lee Apartment Building and Annex | Carolina Beach | `cabe2631-5791-4d1b-949c-99ab5412d12c` | held | HELD | 3.0 |
| [98000231](98000231/README.md) | Hooper, William, School (Former) | Wilmington | `b55a26ea-bcb7-4401-a6d4-fb9384cacd71` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |

## Census refs without a sculpt script yet

- 00001185 Tinga Nursery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01001135 Delgrado School — status unmatched, held: Nearest footprints house-size (252/191/178 m2) vs documented one-story ~13000 sq ft school; no school-size footprint near point, wrong-nearest rejected
- 03000344 Wilmington Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001265 Sunset Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000382 Gabriel's Landing — status unmatched, held: No Overture candidate near point; extant 1936 estate house set back on 39 acres, footprint missing/rematch needed
- 08001414 Westbrook-Ardmore Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000935 Sprunt, James D. and Frances, Cottage — status unmatched, held: NRHP point longitude -83.794 is outside NC (Wrightsville Beach is ~-77.79); candidates are in wrong state and rejected despite score 39.8
- 14000990 Brookwood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000595 Fort Fisher — status unmatched, held: site: tier S, never forced into a building footprint
- 74001364 Wilmington Historic and Archeological District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001284 Market Street Mansion District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 81000424 USS NORTH CAROLINA — status unmatched, held: structure: tier S, never forced into a building footprint
- 82004893 USS NORTH CAROLINA (BB-55) National Historic Landmark — status unmatched, held: structure: tier S, never forced into a building footprint
- 92001086 Carolina Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001334 Masonboro Sound Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000736 Audubon Trolley Station — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000021 Wilmington National Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 99000317 Carolina Heights Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001448 Carolina Heights Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
