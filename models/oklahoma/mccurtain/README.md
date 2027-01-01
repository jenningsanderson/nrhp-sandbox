# McCurtain County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-mccurtain-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 10 · census refs without sculpt: 3
- Index counts: `{"entries": 13, "finished": 1, "held": 9, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000974](02000974/README.md) | Rouleau Hotel | Idabel | `2b0f8a3e-fc06-4bcc-ab39-ed37a5c1f6f2` | held | HELD | 3.0 |
| [72001464](72001464/README.md) | Wheelock Church | Millerton | `ba9e5bf1-27ef-46dc-b38d-a8d41c5f8b7d` | held | HELD | 3.0 |
| [75002068](75002068/README.md) | Gardner, Jefferson, House | Eagletown | `1ded615d-f5d5-431c-8802-5fb64d02c1a0` | finished | PASS | 3.6 |
| [78003083](78003083/README.md) | Barnes-Steverson House | Idabel | `d77215a3-1140-42bd-881a-edab626d2512` | held | HELD | 3.0 |
| [79003137](79003137/README.md) | Frisco Station | Idabel | `1b7b2753-22fa-49e4-8af8-e074e102d8eb` | held | HELD | 3.3 |
| [79003138](79003138/README.md) | Spaulding-Olive House | Idabel | `36ad1959-86d4-4298-bdfc-90d49ae2f112` | held | HELD | 2.7 |
| [80003274](80003274/README.md) | Tiner School | Broken Bow | `67dc8d5e-fcfa-44ba-85bc-1777bf6821a1` | held | HELD | 3.1 |
| [80003275](80003275/README.md) | Garvin Rock Church | Garvin | `97198539-88c4-47b2-a02f-c66a262c13a1` | held | HELD | 3.1 |
| [88001409](88001409/README.md) | Idabel Armory | Idabel | `e33784c8-c4c5-4bfa-9819-dfe214569c46` | held | HELD | 2.7 |
| [88001410](88001410/README.md) | Valliant School Gymnasium--Auditorium | Valliant | `cebb4f79-b935-48ce-838a-b44c06afd0b5` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 66000949 Wheelock Academy — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003082 Harris House — status unmatched, held: no defensible footprint: nearest candidate 254.1m score 0.0
- 79002001 Waterhole Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
