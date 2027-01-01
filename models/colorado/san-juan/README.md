# San Juan County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-san-juan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 0, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000262](00000262/README.md) | Shenandoah--Dives Mill | Silverton | `5eca837f-4939-4869-9983-0fbcec97c5ed` | held | HELD | 2.8 |
| [100005235](100005235/README.md) | Frisco-Bagley Mine and Tunnel | Silverton | `f509ba88-256d-42f7-a392-859eae1200ee` | held | HELD | 2.8 |
| [88001529](88001529/README.md) | Cascade Boy Scout Camp | Durango | `5f490e45-e26e-4cc9-a195-16dd7a867ce5` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 04000384 Martin Mining Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000255 Silverton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000247 Silverton Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
