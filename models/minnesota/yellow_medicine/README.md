# Yellow Medicine County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-yellow_medicine-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 0, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74001046](74001046/README.md) | Volstead, Andrew John, House | Granite Falls | `497afc9d-33b8-4150-b70a-d269f68eadcf` | held | HELD | 2.4 |
| [78001575](78001575/README.md) | Lund, John G., House | Canby | `14935bee-2532-4011-885a-3f4b7759a2fe` | held | HELD | 2.2 |
| [86001356](86001356/README.md) | Lundring Service Station | Canby | `0981af2d-3209-4928-a4da-5a2592b9afcb` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 80002189 Canby Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001331 Swede Prairie Progressive Farmers' Club — status unmatched, held: building unmatched: zero candidates; needs rematch
