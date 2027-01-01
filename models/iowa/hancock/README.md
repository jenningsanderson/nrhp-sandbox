# Hancock County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-hancock-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 9, "finished": 0, "held": 3, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001043](08001043/README.md) | The Avery Theater | Garner | `c2dad8d3-977a-4745-90e8-3cbf84f55014` | held | HELD | 2.7 |
| [81000240](81000240/README.md) | Hancock County Courthouse | Garner | `20aaa392-d3d9-4baf-9627-d02a16815adb` | held | HELD | 3.1 |
| [99000453](99000453/README.md) | Stubbins, George E., House | Britt | `d5fd5e4c-5419-43b1-be3b-2af75e7a5e1a` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 90001686 Pilot Knob State Park, Observation Tower (Area 2) — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 90001687 Pilot Knob State Park, Picnic Shelter (Area 3) — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 90001688 Pilot Knob State Park, Amphitheater (Area 4) — status unmatched, held: structure: tier S, never forced into a building footprint
- 90001689 Pilot Knob State Park, Portals (Area 5a) — status unmatched, held: structure: tier S, never forced into a building footprint
- 90001690 Pilot Knob State Park, Trail Area (Area 6a--6c) — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 95000362 Pilot Knob State Park: Portals in Area 5b — status unmatched, held: district: census only, contributing buildings not individually matched this run
