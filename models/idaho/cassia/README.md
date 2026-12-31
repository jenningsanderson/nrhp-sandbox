# Cassia County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-cassia-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 0, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001058](78001058/README.md) | Swanger Hall | Albion | `7eec59f3-8f9a-4b54-bc89-8bba300b6ad2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.2'}] |
| [86002161](86002161/README.md) | Albion Methodist Church | Albion | `29d9268a-3f5c-465d-8542-aab591c63992` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.4'}] |
| [87001583](87001583/README.md) | Cassia County Courthouse | Burley | `7316db1b-dd34-4bf8-b1d5-f2d6e81db1a0` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/3 = 3.0'}] |

## Census refs without a sculpt script yet

- 66000308 City of Rocks — status unmatched, held: site: tier S, never forced into a building footprint
- 72000439 Granite Pass — status unmatched, held: site: tier S, never forced into a building footprint
- 80001298 Albion Normal School Campus — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001299 Oakley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
