# Isanti County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-isanti-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 9, "finished": 5, "held": 3, "queued": 1, "unmatched": 0, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80002072](80002072/README.md) | St. John's Lutheran Church | Isanti | `a54635f5-8acb-4a73-9fce-058a87fe3c4b` | finished | PASS | 3.7 |
| [80002073](80002073/README.md) | Olson, Oscar, House | Braham | `a02e181d-fba2-452b-acf3-9d94e049aab9` | held | HELD | 2.9 |
| [80002074](80002074/README.md) | Isanti County Courthouse | Cambridge | `bc61d58a-6cd2-43a1-8714-18159a1cc7d4` | finished | PASS | 3.5 |
| [80002075](80002075/README.md) | Linden Barn | Isanti | `56629190-405d-49bf-8811-14265a6132dd` | finished | PASS | 3.9 |
| [80002076](80002076/README.md) | West Riverside School | Cambridge | `2fa44fb7-1d2a-445a-a03d-94e8cb695e28` | finished | PASS | 3.9 |
| [80002077](80002077/README.md) | Svenska Mission Kyrka i Sodre Maple Ridge | Brahm | `b9c8e5b8-aad4-4724-810a-facd791667bd` | finished | PASS | 3.6 |
| [80002078](80002078/README.md) | District No. 1 School | Isanti | `1b542cde-f432-4edc-86a7-99f181307ec6` | held | HELD | 3.4 |
| [80002079](80002079/README.md) | Farmers Cooperative Mercantile Company of West Stanford | Isanti | `bd4862a2-faa2-4c1e-aca9-5c2b085f99bf` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 80002071 Erickson, Edward, Farmstead — status queued, held: identity_held complex farmstead: top candidate reads as barn, no defensible house convergence; needs identity decision
