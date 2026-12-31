# Okfuskee County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-okfuskee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 1, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100009607](100009607/README.md) | Abe Lincoln Trading Company | Clearview | `13bcf2f7-c0e8-4aad-a4fc-21ff03f26d19` | held | HELD | 3.1 |
| [84003377](84003377/README.md) | Okfuskee County Courthouse | Okemah | `d30844c4-3d22-4183-a1a5-bc9be02fdd8d` | finished | PASS | 3.5 |
| [93000156](93000156/README.md) | Weleetka Town Hall and Jail | Weleetka | `b865a6a4-1a39-4b65-9b2f-ea6078a1156c` | held | HELD | 3.1 |
| [98000734](98000734/README.md) | Okemah Armory | Okemah | `c2a3f6da-f031-4920-a337-4e10b5f8fc72` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 75001568 Boley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
