# Traill County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-traill-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 15 · packages built: 15 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 22, "finished": 1, "held": 14, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77001031](77001031/README.md) | Eielson, Carl Ben, House | Hatton | `06c26d12-53e4-4d51-be08-b6ccdfe2a9cd` | held | HELD | 3.4 |
| [77001032](77001032/README.md) | Ness, Andres O., House | Hatton | `01263c5f-ef7e-43a5-919e-3d9ea1100769` | held | HELD | 3.4 |
| [77001033](77001033/README.md) | Great Northern Railway Depot | Mayville | `4d972ea6-5626-4ad2-86f8-a8ac70c81d65` | held | HELD | 3.1 |
| [77001034](77001034/README.md) | Mayville Public Library | Mayville | `b94053b4-739a-4bba-8d6e-1d1388223bb1` | held | HELD | 3.3 |
| [77001035](77001035/README.md) | Robinson, Col. William H., House | Mayville | `c4b5ab49-7840-4d64-9042-2db3ad786f35` | held | HELD | 3.4 |
| [78001995](78001995/README.md) | First State Bank of Buxton | Buxton | `27b878da-f068-4caa-9ea7-c637fb2bf1ea` | held | HELD | 2.6 |
| [79003728](79003728/README.md) | Stomner House | Mayville | `5e41ab24-8f9f-4281-92be-39473267a288` | held | HELD | 3.0 |
| [80002928](80002928/README.md) | Traill County Courthouse | Hillsboro | `18e3cfc1-ff67-4e1d-9c6c-6cc409231a27` | held | HELD | 3.3 |
| [85002793](85002793/README.md) | Goose River Bank | Mayville | `790bb411-c1a7-46ec-958e-6fd5678bf5a0` | held | HELD | 3.2 |
| [85002794](85002794/README.md) | Lura Building | Mayville | `73d0892f-4980-476c-b83d-2a634158851d` | held | HELD | 3.2 |
| [85002831](85002831/README.md) | Delchar Theater | Mayville | `868de78c-d79a-4c8a-957e-5cecc8456b44` | held | HELD | 3.2 |
| [85002906](85002906/README.md) | First National Bank | Mayville | `d4b30842-6e61-4275-a725-8cd210b0ef54` | held | HELD | 3.2 |
| [85003353](85003353/README.md) | Union Block | Mayville | `7fad3a9f-160f-4cf2-aced-0aa80290e313` | held | HELD | 3.2 |
| [85003354](85003354/README.md) | Grinager Mercantile Building | Mayville | `07f1a88b-b867-4a12-8323-e0ffcc7f85f1` | held | HELD | 3.2 |
| [95001488](95001488/README.md) | Plummer, Amos and Lillie, House | Hillsboro | `733d8518-ca51-492f-8616-3f3a394838ae` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 85002343 Ellingson Farm District — status unmatched, held: unmatched: Ellingson Farm District principal 1898 house has no defensible Overture footprint (only 24m2 and 76m2 fragments within 700m); census only, complex not forced
- 85002904 Mayville Historic District — status unmatched, held: district tier S: Mayville Historic District, census only, never forced into a building footprint
- 85002905 Grandins' Mayville Farm District — status unmatched, held: district tier S: Grandins' Mayville Farm District, census only, never forced into a building footprint
- 86001049 Lucken Farm — status unmatched, held: district tier S: Lucken Farm, census only, never forced into a building footprint
- 97000188 Caledonia Bridge — status unmatched, held: structure tier S: Caledonia Bridge, census only, never forced into a building footprint
- 97000190 Viking Bridge — status unmatched, held: structure tier S: Viking Bridge, census only, never forced into a building footprint
- 97000192 Norway Bridge — status unmatched, held: structure tier S: Norway Bridge, census only, never forced into a building footprint
