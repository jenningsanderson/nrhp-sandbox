# Ouray County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-ouray-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [73000483](73000483/README.md) | Beaumont Hotel | Ouray | `61aa4f16-5735-4364-80f3-c40f0e846499` | held | HELD | 2.6 |
| [75000528](75000528/README.md) | Ouray City Hall and Walsh Library | Ouray | `80c29fc5-bab2-4496-9a27-e6acea9a95cd` | held | HELD | 2.1 |
| [95001508](95001508/README.md) | Jackson, George, House | Ridgway | `f70ffa5e-1aad-4f3c-8a29-de2d31b752e8` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 83003537 Ouray Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
