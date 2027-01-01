# Monona County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-monona-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 11, "finished": 3, "held": 2, "queued": 0, "unmatched": 6, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001655](00001655/README.md) | Mann School No. 2 | Moorhead | `b6b91234-4806-435a-9cb2-f03bbe05195c` | finished | PASS | 3.7 |
| [12000779](12000779/README.md) | Ingemann Danish Evangelical Lutheran Church and Cemetery | Moorhead | `dce1d70a-3ae0-43f1-8450-dc2b543e3daa` | finished | PASS | 3.5 |
| [79000917](79000917/README.md) | Onawa Public Library | Onawa | `197c2781-64d5-478a-a712-2ade16c32818` | held | HELD | 2.8 |
| [81000257](81000257/README.md) | Monona County Courthouse | Onawa | `7418d582-eac3-4cde-849e-525b754cfea9` | finished | PASS | 3.6 |
| [90001217](90001217/README.md) | Trinity Memorial Episcopal Church | Mapleton | `02571336-4a25-477b-808f-6e6f2c235bde` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 100006221 South Jordan Cemetery — status unmatched, held: site: census only
- 86001463 Round Barn, Cooper Township — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 90001194 Onawa IOOF Opera House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 90001216 Whiting, Newell A., House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 91001839 Jones Creek Watershed Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 99000313 Garretson Outlet Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
