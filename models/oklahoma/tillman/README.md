# Tillman County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-tillman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 6 · census refs without sculpt: 4
- Index counts: `{"entries": 10, "finished": 4, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [84003441](84003441/README.md) | Laney, J. D., House | Frederick | `1b53bf3a-21e0-48de-b533-08b6fdc416c6` | finished | PASS | 3.5 |
| [84003455](84003455/README.md) | Tillman County Courthouse | Frederick | `0b3608ac-ca17-45d8-9ff0-9d9c31d88cf4` | finished | PASS | 3.6 |
| [91000310](91000310/README.md) | Hubbard, William and Mabel Donahoo, House | Grandfield | `7fa90e24-d017-4b4b-b5fd-04da4fa0e5e2` | held | HELD | 3.1 |
| [92000796](92000796/README.md) | Tillman County Bank of Grandfield | Grandfield | `87e96483-cb6d-46eb-b7a0-93dc9e238f06` | held | HELD | 3.4 |
| [92000797](92000797/README.md) | Humphreys Drugstore Building | Grandfield | `8a10ea4c-ee22-4cbd-9053-69225fc03d72` | finished | PASS | 3.5 |
| [96000978](96000978/README.md) | Rock Island Depot | Grandfield | `7a078555-c6f6-4187-9b77-19217791e245` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 02000656 Grandfield Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010779 Tipton Orphans Home — status unmatched, held: no defensible footprint: nearest candidate 219.7m score 0.0
- 16000851 Manitou Jail — status unmatched, held: no defensible footprint: nearest candidate 8.2m score 31.8
- 84000377 Ramona Theatre — status unmatched, held: no defensible footprint: nearest candidate 9.8m score 30.2
