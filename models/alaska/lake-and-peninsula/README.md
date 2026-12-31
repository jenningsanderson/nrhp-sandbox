# Lake and Peninsula County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-lake-and-peninsula-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 6, "finished": 0, "held": 0, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 03000192 Kukak Cannery Archeological Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000240 Bly, Dr. Elmer, House — status unmatched, held: no defensible footprint: documented 23x37ft log house (79m2) absent; nearest candidates are ~32m2 wall-tent-compound units 2-18m away, rejected as too-small/wrong building
- 06000241 Proenneke, Richard, Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002107 Hammond, Jay and Bella, Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000348 Wassillie Trefon Dena'ina Fish Cache — status unmatched, held: structure: tier S, never forced into a building footprint
- 13000379 LIBBY'S NO. 23 (bristol bay double ender) — status unmatched, held: structure: tier S, never forced into a building footprint
