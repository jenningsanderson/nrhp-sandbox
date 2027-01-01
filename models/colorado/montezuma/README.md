# Montezuma County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-montezuma-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 11 · census refs without sculpt: 10
- Index counts: `{"entries": 21, "finished": 0, "held": 11, "queued": 0, "unmatched": 10, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001009](03001009/README.md) | Bauer Bank Block | Mancos | `4ed3a327-90fb-475e-bed1-335a69e3b593` | held | HELD | 3.0 |
| [08001317](08001317/README.md) | Montezuma Valley National Bank and Store Building | Cortez | `4f88dc1f-d456-4c0f-9488-51ada717e43e` | held | HELD | 2.5 |
| [100009564](100009564/README.md) | Exon & Rush Meat Market and Mercantile | Dolores | `ce7fd3c2-a5d7-4b4f-9713-6661498aa372` | held | HELD | 2.7 |
| [100011174](100011174/README.md) | Rock Springs Ranger Station | Mesa Verde National Park | `923fd67b-4878-473b-9efa-2ed675752f55` | held | HELD | 2.9 |
| [100011175](100011175/README.md) | Park Point Fire Lookout | Mesa Verde National Park | `dad42ea6-f943-46bb-be48-97feeed96378` | held | HELD | 2.9 |
| [100011177](100011177/README.md) | Entrance Residence, Check Station Residence | Mesa Verde National Park | `f7526ab4-d120-4ab9-8fed-7f998c3d5ebf` | held | HELD | 3.0 |
| [16000098](16000098/README.md) | Cortez High School | Cortez | `b3e55b54-5835-417e-9211-3a3cdb2cab26` | held | HELD | 2.1 |
| [91001740](91001740/README.md) | Mancos High School | Mancos | `f4c6705c-1f00-4768-84a5-8f8baa5f2749` | held | HELD | 3.1 |
| [95001248](95001248/README.md) | Ertel Funeral Home | Cortez | `6cc129d0-1a3e-40f5-9ef6-dc9718df8691` | held | HELD | 2.8 |
| [96000543](96000543/README.md) | Lebanon School | Dolores | `3c0ffc2d-d67d-4d64-96ac-b4f2526bb8fd` | held | HELD | 2.8 |
| [97000045](97000045/README.md) | Wrightsman House | Mancos | `64030d21-3b2a-422a-a463-1e171ee08ca1` | held | HELD | 2.4 |

## Census refs without a sculpt script yet

- 100001792 Haynie Site — status unmatched, held: site: tier S, never forced into a building footprint
- 100011176 Chapin Mesa Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000146 Montezuma Valley Irrigation Company Flume No. 6 — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000250 Hovenweep National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000251 Mesa Verde National Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000252 Yucca House National Monument — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000253 Lowry Ruin — status unmatched, held: structure: tier S, never forced into a building footprint
- 87001410 Mesa Verde Administrative District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002183 Mancos Opera House — status unmatched, held: no defensible footprint: nearest candidate 273.3m score 0
- 89000018 Southern Hotel — status unmatched, held: no defensible footprint: nearest candidate 291.8m score 0
