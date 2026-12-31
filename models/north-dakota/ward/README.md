# Ward County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-ward-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 15, "finished": 3, "held": 7, "queued": 0, "unmatched": 5, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000060](05000060/README.md) | Our Savior's Scandinavian Lutheran Church | Coulee | `5c0a9da0-ce41-476b-ad6d-41b967aa58b6` | held | HELD | — |
| [78001996](78001996/README.md) | Soo Line Passenger Depot | Minot | `cf5c8043-e134-4be4-b25d-6ee00158e270` | held | HELD | — |
| [80002929](80002929/README.md) | Minot Carnegie Library | Minot | `e193219b-c735-4bda-a06a-83eae9989a13` | finished | HELD | — |
| [80002930](80002930/README.md) | U.S. Post Office | Minot | `9c462e9c-0a15-4267-b9bc-3707c42e10e1` | held | HELD | — |
| [83001941](83001941/README.md) | Union National Bank and Annex | Minot | `e27ffb6e-c2b7-4007-95d7-c6786319e10b` | finished | HELD | — |
| [84002771](84002771/README.md) | Carr, Andrew, Sr., House | Minot | `4e45d564-741c-4fe6-9d9f-649e198d9894` | held | HELD | — |
| [84002773](84002773/README.md) | Tufveson House | Minot | `1e89fc63-a73e-4929-b076-b0a77a7910ac` | held | HELD | — |
| [85002997](85002997/README.md) | Ward County Courthouse | Minot | `1c18b9bb-9ef5-4a5b-a2f8-d3318ee8847b` | finished | HELD | — |
| [86002760](86002760/README.md) | Glick, Levi, Round Barn | Surrey | `16a45da2-f534-4e5c-8bca-8267e5333c78` | held | HELD | — |
| [86002816](86002816/README.md) | Westland Oil Filling Station | Minot | `29a936f6-775e-4f48-a8df-78946dc4fa2d` | held | HELD | — |

## Census refs without a sculpt script yet

- 06000474 South Prairie Community Hall — status unmatched, held: unmatched: South Prairie Community Hall removed from NRHP 2026-03-23 and no defensible footprint at site; no model
- 75001307 Eastwood Park Bridge — status unmatched, held: structure: Eastwood Park Bridge tier S, never forced into a building footprint
- 86002818 Minot Industrial Historic District — status unmatched, held: district: Minot Industrial Historic District census only, never forced into a building footprint
- 86002823 Minot Commercial Historic District — status unmatched, held: district: Minot Commercial Historic District census only, never forced into a building footprint
- 86002824 Eastwood Park Historic District — status unmatched, held: district: Eastwood Park Historic District census only, never forced into a building footprint
