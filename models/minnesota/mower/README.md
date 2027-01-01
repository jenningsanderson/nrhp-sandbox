# Mower County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-mower-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 10, "finished": 1, "held": 8, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75000997](75000997/README.md) | Exchange State Bank | Grand Meadow | `bcf9b73d-63b8-462e-af63-6be6607a059b` | held | HELD | 2.6 |
| [82002989](82002989/README.md) | Cook-Hormel House | Austin | `1399a667-29b0-4f1e-a128-debacbaf1933` | held | HELD | 2.8 |
| [86000441](86000441/README.md) | Wright, Arthur W., House | Austin | `a51f35b9-88f3-4467-9d81-b77dd5d2a0ca` | held | HELD | 3.0 |
| [86000442](86000442/README.md) | First National Bank of Adams | Adams | `2d547d5b-14ee-4136-9807-605c4918fa0b` | held | HELD | 3.4 |
| [86000445](86000445/README.md) | First State Bank of LeRoy | LeRoy | `e3088013-48e0-417b-9d9d-c3b635e1e738` | held | HELD | 2.8 |
| [86000447](86000447/README.md) | LeRoy Public Library | LeRoy | `e6b8b5a4-43b2-4a1d-9964-9f43ea4d5947` | finished | PASS | 3.6 |
| [86000867](86000867/README.md) | Freund Store | Adams | `ad412056-f078-4ea4-a4f2-4eb9537b68c0` | held | HELD | 2.6 |
| [86001278](86001278/README.md) | Booth Post No. 130--Grand Army of the Republic Hall | Grand Meadow | `5d328c91-83ae-4380-8bd0-e4bc493f8b8d` | held | HELD | 3.2 |
| [86002906](86002906/README.md) | Paramount Theater | Austin | `c4123248-836e-4f73-9fae-dfd7d78a4db6` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 98000718 Bridge No. 5388 — status unmatched, held: structure: tier S, never forced into a building footprint
