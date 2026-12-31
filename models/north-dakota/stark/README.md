# Stark County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-stark-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000280](08000280/README.md) | Elks Club and Store Building--Dickenson Lodge #1137 | Dickinson | `63027f19-334a-4062-87ca-8c7443b50f86` | held | HELD | 3.4 |
| [08000735](08000735/README.md) | Dickinson (Carnegie Area) Public Library | Dickinson | `5572852a-2b6d-4c8c-b1e2-acf21220d4eb` | held | HELD | 3.0 |
| [85002991](85002991/README.md) | Stark County Courthouse | Dickinson | `6fbb1e63-363b-46d9-a90a-eebb1fd772d1` | finished | PASS | 3.5 |
| [89001757](89001757/README.md) | US Post Office--Dickinson | Dickinson | `0c08039f-e628-42ee-9b48-efbe4f91f4d5` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 86002758 Gerhardt Octagonal Pig House — status unmatched, held: no defensible footprint: Gerhardt Octagonal Pig House absent from Overture within 800m of census point and nomination UTM, photos not digitized
- 97000285 Dickinson State Normal School Campus District — status unmatched, held: district: Dickinson State Normal School Campus District, 3 contributing buildings; district never forced, tier district
