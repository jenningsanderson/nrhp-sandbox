# Pontotoc County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-pontotoc-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 6 · census refs without sculpt: 3
- Index counts: `{"entries": 9, "finished": 3, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000258](07000258/README.md) | Meaders, F.W., House | Ada | `5be003c2-4bdf-42ad-a6fc-8544fee38b80` | held | HELD | 3.2 |
| [84003418](84003418/README.md) | Pontotoc County Courthouse | Ada | `fb2781f7-6291-46eb-96ae-023b93e72756` | finished | PASS | 3.5 |
| [86003470](86003470/README.md) | East Central State Normal School | Ada | `0fa06ec2-d744-48d3-92d8-78d92d1964b5` | held | HELD | 3.2 |
| [89001950](89001950/README.md) | Ada Public Library | Ada | `12b8f739-b5d5-4499-acdb-04a406400ab1` | held | HELD | 3.2 |
| [97001151](97001151/README.md) | Roff Armory | Roff | `df259ce2-87bd-4d00-b9fc-829adfd15b12` | finished | PASS | 3.8 |
| [99001426](99001426/README.md) | Sugg Clinic | Ada | `191d2d3e-83c3-4360-91f1-edccbf5e8b7d` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 00000623 Wintersmith Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001699 Bebee Field Round House — status unmatched, held: no defensible footprint: nearest candidate 86.1m score 0.0
- 85002560 Mijo Camp Industrial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
