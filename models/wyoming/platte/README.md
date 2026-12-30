# Platte County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-platte-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 14, "finished": 1, "held": 2, "queued": 0, "unmatched": 11, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001004](08001004/README.md) | Platte County Courthouse | Wheatland | `7cf8d1d1-4dae-4bdc-983f-18c65377f0e8` | finished | PASS | 3.6 |
| [100007867](100007867/README.md) | Chugwater Soda Fountain | Chugwater | `6715292a-6b07-43bd-bc40-31965edb33f6` | held | HELD | 3.1 |
| [66000760](66000760/README.md) | Swan Land and Cattle Company Headquarters | Chugwater | `7c9eccf8-fa70-4f2a-8984-ceea8710e798` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 05000925 Sunrise Mine Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006269 Wheatland Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000047 Grant, Duncan, Ranch Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000761 Oregon Trail Ruts — status unmatched, held: site: tier S, never forced into a building footprint
- 70000674 Register Cliff — status unmatched, held: site: tier S, never forced into a building footprint
- 80004051 Guernsey Lake Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003696 Diamond Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000431 EWZ Bridge over East Channel of Laramie River — status unmatched, held: structure: tier S, never forced into a building footprint
- 95001073 Grant, Robert, Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000077 Wheatland Railroad Depot — status unmatched, held: demolished and removed from Register (2017 removal doc); candidate is a neighbour, not depot
- 97001260 Lake Guernsey State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
