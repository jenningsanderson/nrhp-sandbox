# Marion County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-marion-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 5 · census refs without sculpt: 6
- Index counts: `{"entries": 11, "finished": 0, "held": 5, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [71000457](71000457/README.md) | Ford House | Sandy Hook | `90974915-131d-4532-9cbb-423f64d67245` | held | HELD | 2.9 |
| [81000329](81000329/README.md) | U.S. Post Office | Columbia | `95cc48b0-c40a-47c8-9450-e131669c3c47` | held | HELD | 3.3 |
| [95000178](95000178/README.md) | Marion County Courthouse and Jail | Columbia | `d3e909c8-aa82-49c2-8deb-67934c25262c` | held | HELD | 3.0 |
| [95000787](95000787/README.md) | Superintendent's Home at Columbia Training School | Columbia | `e1c0d523-bbb1-4782-8272-40fb82b6020e` | held | HELD | 3.4 |
| [98001335](98001335/README.md) | Lampton--Thompson--Bourne House | Columbia | `8866b202-d00c-458a-9e3b-ccd2489ef1b9` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 08000672 Broad Street--Church Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000625 Columbia North Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14001156 Columbia Country Club — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82004836 Keys Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000633 Downtown Columbia Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001140 Downtown Columbia Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
