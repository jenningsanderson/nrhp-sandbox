# Pushmataha County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-pushmataha-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 0, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79002024](79002024/README.md) | Albion State Bank | Albion | `52782c61-91dc-433f-8a8b-d1365ecb8ab9` | held | HELD | 3.2 |
| [80003298](80003298/README.md) | Antlers Frisco Depot and Antlers Spring | Antlers | `0cf561bb-445a-4c89-8aba-06a25fea1c3b` | held | HELD | 2.6 |
| [88001418](88001418/README.md) | Clayton High School--Auditorium | Clayton | `096de8ab-d114-41a0-a99c-66d902cb0b2e` | held | HELD | 3.4 |
| [88001419](88001419/README.md) | Fewell School | Nashoba | `3dc73cad-16ce-4c3d-bb93-07b1dde07608` | held | HELD | 3.2 |
| [88001420](88001420/README.md) | Snow School | Snow | `c4e9291b-659e-4db3-865e-e83317c7728d` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 100010524 Frisco Railroad Depot — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 15000579 Baggs, James Martin, Log Barn — status unmatched, held: no defensible footprint: nearest candidate 33.1m score 6.9
- 70000537 Tuskahoma — status unmatched, held: no defensible footprint: nearest candidate 9.7m score 30.3
- 79002025 Kosyk, Mato, House — status unmatched, held: no defensible footprint: nearest candidate 94.2m score 0.0
