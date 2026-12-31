# Montgomery County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-montgomery-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 5 · census refs without sculpt: 8
- Index counts: `{"entries": 13, "finished": 1, "held": 4, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001230](01001230/README.md) | Mount Ida Cities Service Filling Station | Mount Ida | `914fff58-c983-43d2-a46d-decd3ce79230` | held | HELD | 3.0 |
| [76000441](76000441/README.md) | Montgomery County Courthouse | Mount Ida | `9740c114-b7ed-40e1-a2f0-147b3e5f9406` | finished | PASS | 3.6 |
| [84000007](84000007/README.md) | Huddleston Store and McKinzie Store | Pine Ridge | `261356cd-e0cb-4f2f-8024-80d18618d9b2` | held | HELD | 3.4 |
| [85003069](85003069/README.md) | Reeves-Melson House | Bonnerdale | `b21169ec-20e5-4b40-b1fd-922f1c7dd933` | held | HELD | 3.2 |
| [93001101](93001101/README.md) | Womble District Administration House No. 1 | Mt. Ida | `e21e382d-ed91-4c1a-9362-4c22df63353a` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 02000485 Caddo Valley Academy Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000465 Guinn Dipping Vat — status unmatched, held: structure: tier S, never forced into a building footprint
- 06000467 Cogburn Dipping Vat — status unmatched, held: structure: tier S, never forced into a building footprint
- 07000201 CCC Company 741 Powder Magazine Historic District — status unmatched, held: structure: tier S, never forced into a building footprint
- 93000092 Norman Town Square — status unmatched, held: site: tier S, never forced into a building footprint
- 93001083 Collier Springs Shelter — status unmatched, held: no candidate footprint within 300m of NRHP point
- 93001087 Crystal Springs Camp Shelter — status unmatched, held: no candidate footprint within 300m of NRHP point
- 93001088 Crystal Springs Dam — status unmatched, held: structure: tier S, never forced into a building footprint
