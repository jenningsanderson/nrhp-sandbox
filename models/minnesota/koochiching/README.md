# Koochiching County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-koochiching-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 10, "finished": 2, "held": 3, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000538](04000538/README.md) | Baker, Alexander, School and E.W. Backus Junior High School | International Falls | `86fda92a-186d-46b0-a3ec-65f7848ac699` | held | HELD | 2.8 |
| [100002502](100002502/README.md) | Ranier Community Building | Ranier | `61296b45-7e2c-424c-adc8-b9c4562a86a6` | held | HELD | 3.0 |
| [100002503](100002503/README.md) | Williams Township School | Clementson | `340967b0-3c3d-4f95-a65c-8844f99cec10` | held | HELD | 3.5 |
| [77000749](77000749/README.md) | Koochiching County Courthouse | International Falls | `a90969ac-96bd-4f52-b302-f46d39383d01` | finished | PASS | 3.6 |
| [83000906](83000906/README.md) | Finstad's Auto Marine Shop | Ranier | `c59ee435-f55e-4c7e-b6de-bedcaa841ca6` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 00000570 Oberholtzer, Ernest C., Rainy Lake Islands Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000226 Little American Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 77000155 Gold Mine Sites — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000908 Sts. Peter and Paul Russian Orthodox Church — status unmatched, held: nearest score0 101m; no defensible footprint
- 83000909 White, Francis, Homestead — status unmatched, held: only candidate score0 57.2m; no defensible footprint
