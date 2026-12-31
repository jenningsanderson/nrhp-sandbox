# Hot Springs County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-hot-springs-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 10, "finished": 1, "held": 2, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007161](100007161/README.md) | Malta Lodge No. 17 AF&AM | Thermopolis | `e32315bf-33bc-4874-8a9f-d91ffe26b953` | held | HELD | 2.9 |
| [87000784](87000784/README.md) | US Post Office--Thermopolis Main | Thermopolis | `ca2fb6fd-3084-41f9-a7eb-69367f09b227` | finished | PASS | 3.5 |
| [93001473](93001473/README.md) | Halone, Alex, House | Thermopolis | `ad926c50-f704-452a-a78b-d2da3a496c55` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 11000875 Kirby Jail and Town Hall — status unmatched, held: held-unmatched: 44.6m2 jail footprint absent from Overture; candidates 270-292m south are houses
- 70000671 Woodruff Cabin Site — status unmatched, held: site: tier S, never forced into a building footprint
- 74002286 Bates Battlefield — status unmatched, held: site: tier S, never forced into a building footprint
- 84003668 Downtown Thermopolis Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000423 CQA Four Mile Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000424 EFP Bridge over Owl Creek — status unmatched, held: structure: tier S, never forced into a building footprint
- 93000231 Callaghan Apartments — status unmatched, held: held-unmatched: extant Plaza Hotel, footprint missing/merged beyond defensible assignment in this release
