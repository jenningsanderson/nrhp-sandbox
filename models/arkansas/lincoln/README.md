# Lincoln County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 10, "finished": 2, "held": 2, "queued": 0, "unmatched": 6, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100010309](100010309/README.md) | Cummins Prison Chapel | Grady | `3f5baa43-bb5d-459c-a3c2-b1673f5736fa` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/2/3 = 2.6'}] |
| [87002496](87002496/README.md) | Mt. Zion Presbyterian Church | Relfs Bluff | `62e5e3db-95bf-41d0-a9ee-b9df761667b4` | finished | PASS | 4.0 |
| [92001343](92001343/README.md) | Crow, Oscar, House | Star City | `b3d6fc66-7045-409d-8816-846e4e7ea38d` | held | PASS | 3.6 |
| [94000141](94000141/README.md) | Lincoln County Courthouse | Star City | `7ed06dc2-ce3b-4b11-8a85-76435fbe4f46` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00000607 Parker House — status unmatched, held: no defensible footprint: nearest candidate 74.9m score 0.0
- 03000464 Rice Family Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 10001156 Tracy, Charles Hampton, House — status unmatched, held: no defensible footprint: nearest candidate 193.4m score 0.0
- 76000426 Crow House — status unmatched, held: no defensible footprint: nearest candidate 13.4m score 26.6
- 96000448 Star City Confederate Memorial — status unmatched, held: object: tier S, never forced into a building footprint
- 99000152 Star City Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
