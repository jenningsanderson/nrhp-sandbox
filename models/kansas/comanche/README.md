# Comanche County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-comanche-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000395](02000395/README.md) | Comanche County Courthouse | Coldwater | `ca65db80-7156-4c7f-94f7-b526f9265fdb` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 05000010 Chief Theater — status unmatched, held: no defensible footprint: documented 28x120ft theater, nearest candidates fragments 108/132/61m2 misaligned, 583m2 candidate across Main rejected; footprint absent/fragmented in Overture 2026-12-16.0
- 05001244 Protection High School — status unmatched, held: no defensible footprint: large T-plan school, all candidates fragments <=142.9m2; apparently demolished or missing from Overture
