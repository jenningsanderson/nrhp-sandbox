# Logan County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-logan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 7 · census refs without sculpt: 4
- Index counts: `{"entries": 11, "finished": 1, "held": 6, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001121](01001121/README.md) | Sterling Public Library | Sterling | `75124251-4858-47ca-8871-6d5411784b6d` | held | HELD | 3.0 |
| [79000615](79000615/README.md) | Logan County Courthouse | Sterling | `7c30a686-47ba-413b-811b-1375fd1b1cc3` | held | HELD | 3.2 |
| [82002304](82002304/README.md) | First United Presbyterian Church | Sterling | `795c607e-4e16-4171-9243-e46b1c45b476` | held | HELD | 2.9 |
| [82002305](82002305/README.md) | I and M Building | Sterling | `365ece78-ea44-425a-8661-b60248692356` | held | HELD | 2.7 |
| [82002306](82002306/README.md) | St. Anthony's Roman Catholic Church | Sterling | `62ea0c30-2844-4244-bc55-44ee73206093` | held | HELD | 2.6 |
| [84000864](84000864/README.md) | Harris, W. C., House | Sterling | `bc3d3030-e60a-4e47-9fc8-b766bb784b71` | finished | PASS | 3.5 |
| [86000187](86000187/README.md) | US Post Office, Federal Building, and Federal Courthouse--Sterling Main | Sterling | `bdfb558b-ed9a-4af6-972b-9f834e373103` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 04000261 Powell and Blair Stone Ranch — status unmatched, held: no defensible footprint: nearest candidate 299.5m score 2.2
- 13000592 Downtown Sterling Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000866 Luft, Conrad, Sr., House — status unmatched, held: no defensible footprint: nearest candidate 25.9m score 14.1
- 86000210 Sterling Union Pacific Railroad Depot — status unmatched, held: no defensible footprint: nearest candidate 294.7m score 0
