# Calhoun County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-calhoun-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 2, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000433](08000433/README.md) | Hampton Masonic Lodge Building | Hampton | `0b186a9f-6ca3-4b27-a37b-7d8e740680f4` | held | HELD | 2.8 |
| [100002448](100002448/README.md) | Shumaker Naval Ammunition Depot (NAD) 500-Man Barracks | East Camden | `5e7fe8ea-77f6-4f5f-9785-1687f38924a9` | held | HELD | 3.4 |
| [100002449](100002449/README.md) | Shumaker Naval Ammunition Depot (NAD) Administration Building | East Camden | `acbedc21-fad7-4a24-a3f9-4b6a6059ba0f` | finished | PASS | 3.8 |
| [76000390](76000390/README.md) | Calhoun County Courthouse | Hampton | `d9df94c2-a376-4a37-893d-a73dbe42f321` | held | HELD | 3.4 |
| [76000391](76000391/README.md) | Dunn House | Hampton | `f186d271-cc3e-4642-a547-655708da3c58` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 06000909 Hampton Waterworks — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000340 Hampton Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 83003458 Ouachita River Lock and Dam No. 8 — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000610 State Highway 274 Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
