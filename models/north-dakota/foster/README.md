# Foster County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-foster-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 2, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80002911](80002911/README.md) | Foster County Courthouse | Carrington | `6471ed83-0aaa-4fc4-ae11-ab9a0d385970` | finished | PASS | 3.6 |
| [89001754](89001754/README.md) | US Post Office--Carrington | Carrington | `d78395f1-4984-4928-9be1-b6a2cd12b27c` | finished | PASS | 3.7 |
| [92001604](92001604/README.md) | Putnam, Thomas Nichols, House | Carrington | `51e21187-32f6-4a38-bb77-2f3e1e96262d` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 86002751 McHenry Railroad Loop — status unmatched, held: structure: tier S, never forced into a building footprint (McHenry Railroad Loop), despite polygon-overlap candidates
- 87001781 Hall, Ralph, Farm District — status unmatched, held: district: census only, never forced into a building footprint (Ralph Hall Farm District, 3 contributing buildings)
- 97000174 Grace City Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Grace City Bridge); no candidates
