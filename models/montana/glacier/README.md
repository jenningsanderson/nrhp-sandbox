# Glacier County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-glacier-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 17 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 17, "finished": 15, "held": 2, "queued": 0, "publishableRefs": 15}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000203](01000203/README.md) | Lee Creek Snowshoe Cabin | Glacier National Park | `1a09afe4-9f8b-4eb2-b8b5-eca51a30a29d` | finished | finished | — |
| [06000252](06000252/README.md) | Babb--Piegan, Montana, Inspection Station | Babb | `7cbdddd8-0357-47c1-a061-a26c9d75708d` | finished | finished | — |
| [06000744](06000744/README.md) | Chief Mountain Border Station and Quarters | Babb | `087d5211-bc3a-4a74-b7bf-54b5aa9702c3` | finished | finished | — |
| [08000334](08000334/README.md) | Logan Pass Visitor Center | Saint Mary | `d34187a3-eec7-4654-9f1d-9404fdb90495` | finished | finished | — |
| [08000335](08000335/README.md) | Saint Mary Visitor Center, Entrance Station and Checking Stations | Saint Mary | `46612973-92c0-48e3-a488-66043caebac2` | finished | finished | — |
| [100004092](100004092/README.md) | Glacier Park Women's Club | East Glacier Park | `b16b2007-dfed-4d4e-ab55-78a826ac5690` | finished | finished | — |
| [100007922](100007922/README.md) | River View Dairy Barn | Cut Bank | `1bdded14-def9-4548-b683-871088d3dca7` | finished | finished | — |
| [13000446](13000446/README.md) | Glacier County Courthouse | Cut Bank | `027eb113-bf9b-4461-871d-c8b9026bde46` | finished | finished | — |
| [82003170](82003170/README.md) | Holy Family Mission | Browning | `acf5f14f-9a5f-4acc-a681-1e28b963874b` | finished | finished | — |
| [95001568](95001568/README.md) | Goathaunt Bunkhouse | St. Mary | `649d0264-1cee-4d51-a286-02e760036b35` | finished | finished | — |
| [95001570](95001570/README.md) | Many Glacier Barn and Bunkhouse | St. Mary | `41d8eed1-ec29-4a03-bdb2-2312329001cd` | finished | finished | — |
| [95001571](95001571/README.md) | Many Glacier Campground Camptender's Cabin | St. Mary | `237d1730-1c52-4673-8395-6892628d1439` | finished | finished | — |
| [95001575](95001575/README.md) | Roes Creek Campground Camptender's Cabin | St. Mary | `16f3c54c-2077-40e2-9e1f-3cce7ee87a23` | finished | finished | — |
| [95001577](95001577/README.md) | Swanson Boathouse | East Glacier | `65117029-c6f4-4107-8a88-ea6cadff0eb6` | finished | finished | — |
| [95001580](95001580/README.md) | Two Medicine Campground Camptender's Cabin | East Glacier | `a27149ca-c0c8-434b-8cb3-e41d9ef192ec` | finished | finished | — |
| [99000775](99000775/README.md) | Kootenai Creek Snowshoe Cabin | St. Mary | `26fb5a96-3571-409b-9c57-c39345aa7c9a` | held | held | — |

## Census refs without a sculpt script yet

- 99000776  — status held, held: 0 buildings in 1km envelope in latest Overture 2026-12-16.0. Held unmatched census entry, no model file.
