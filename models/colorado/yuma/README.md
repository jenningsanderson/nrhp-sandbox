# Yuma County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-yuma-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 1, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000577](13000577/README.md) | Cliff Theater | Wray | `6952abfa-605a-4282-9975-45ee939ebf65` | held | HELD | 3.2 |
| [85000086](85000086/README.md) | Boggs Lumber and Hardware Building | Eckley | `2295b68a-ff4c-437a-b910-b4a39af19439` | held | HELD | 3.0 |
| [89002378](89002378/README.md) | Lett Hotel | Yuma | `f4899dea-8910-422f-89e6-b95cbb54bc91` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 05000652 Zion, Walter and Anna, Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000569 Beecher Island Battleground — status unmatched, held: site: tier S, never forced into a building footprint
