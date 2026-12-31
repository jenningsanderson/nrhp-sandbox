# La Moure County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-la_moure-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000659](05000659/README.md) | Dagen's Grocery | Jud | `053ea9c3-7bce-415c-a9b2-95a4a4ff2264` | held | HELD | 3.0 |
| [80004284](80004284/README.md) | La Moure County Courthouse | La Moure | `8d5e94d5-d202-420c-9195-44ca7344a316` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 86002753 Rodman Octagonal Barn — status unmatched, held: demolished: removed from National Register 2015 at SHPO request (Text PDF removal memo: 'The building has been demolished'); no model, census only
