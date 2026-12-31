# Montgomery County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-montgomery-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 0, "held": 6, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001059](00001059/README.md) | Stafford's Wells Hotel | Winona | `3bba3a67-30d8-4eca-9e9a-071b9417e958` | held | HELD | 3.3 |
| [05000740](05000740/README.md) | Immanuel Episcopal Church | Winona | `ccbf079a-1191-40f0-824a-4b1c165735aa` | held | HELD | 3.2 |
| [09000113](09000113/README.md) | Winona Community House | Winona | `a49ec053-38d9-42e3-a5b1-9a7dfdc8c810` | held | HELD | 3.1 |
| [79001332](79001332/README.md) | Wisteria Hotel | Winona | `f26ce94b-223b-4fb0-9540-e976bde13234` | held | HELD | 3.3 |
| [81000330](81000330/README.md) | U.S. Post Office | Winona | `db035216-c627-471c-8250-4f4be648f4a8` | held | HELD | 3.2 |
| [90001077](90001077/README.md) | Purnell, James C., House | Winona | `9ade911f-a4c6-4ce9-8a7b-65b97decc49f` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 15000303 Winona Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000659 Winona Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
