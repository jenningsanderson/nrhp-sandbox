# Lyon County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-lyon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 1, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001244](78001244/README.md) | First Methodist Church | Rock Rapids | `2e52de3c-35b2-4ec9-9734-f2614c39f1e7` | held | HELD | 2.9 |
| [79000913](79000913/README.md) | Lyon County Courthouse | Rock Rapids | `6c12e239-81a2-4d44-b7e4-7c5989198bec` | finished | PASS | 3.5 |
| [99000737](99000737/README.md) | Reynolds, Charles B., Round Barn | Doon | `e371871d-dd95-4685-b21f-d5de946def5a` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 74000797 Melan Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000783 Burlington, Cedar Rapids, and Northern Railroad-Rock Rapids Station, Railroad Track and Bridge — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 94001137 Broad View Ranch Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 94001138 Duncan--Duitsman Farm Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 98000510 Klondike Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
