# Grant County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 6 · census refs without sculpt: 4
- Index counts: `{"entries": 10, "finished": 0, "held": 6, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [86002848](86002848/README.md) | Butler, Dr. John L., House | Sheridan | `51c3976d-c94c-4f60-8a4d-6bb85ff864d9` | held | HELD | 3.4 |
| [91000583](91000583/README.md) | Glaser--Kelly House | Sheridan | `1113761c-f418-404f-9a3a-13d2f7d09708` | held | HELD | 3.2 |
| [91000693](91000693/README.md) | Oak Grove School | Oak Grove Community | `fd672ccb-b62b-4a2d-82c1-65dc23c8a453` | held | HELD | 3.4 |
| [99001246](99001246/README.md) | Koon House #4 | Sheridan | `d3f62522-f584-49bd-8df1-09b1ff10e672` | held | HELD | 3.0 |
| [99001248](99001248/README.md) | Koon House #2 | Sheridan | `59181e16-9e9b-4359-b107-662258a7197e` | held | HELD | 2.6 |
| [99001249](99001249/README.md) | Koon House #1 | Sheridan | `f49f1fb4-4add-471e-81e8-906b82219cf9` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 04001494 Byrd, Samuel D., Sr., Homestead — status unmatched, held: no defensible footprint: nearest candidate 55.4m score 0.0
- 70000120 Jenkins' Ferry Battleground — status unmatched, held: site: tier S, never forced into a building footprint
- 99001245 Koon House #6 — status unmatched, held: no defensible footprint: nearest candidate 56.8m score 0.0
- 99001247 Koon House #3 — status unmatched, held: no defensible footprint: nearest candidate 12.6m score 27.4
