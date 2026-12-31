# Lee County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-lee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 7 · census refs without sculpt: 4
- Index counts: `{"entries": 11, "finished": 1, "held": 6, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001267](06001267/README.md) | Marianna National Guard Armory | Marianna | `8b6340ad-6c3b-425f-888d-d782ce5dcac2` | held | HELD | 2.8 |
| [06001281](06001281/README.md) | Marianna Waterworks | Marianna | `9792cddf-9bb0-4e58-84ff-98e276ef14fd` | held | HELD | 2.8 |
| [79000445](79000445/README.md) | Elks Club | Marianna | `8b6cd86d-cc91-434c-b18c-b81b74d5d084` | finished | PASS | 3.8 |
| [82000857](82000857/README.md) | McClintock House | Marianna | `4d943c67-ce06-482a-8ab9-60ac80140536` | held | HELD | 2.8 |
| [94000827](94000827/README.md) | Marianna Missouri--Pacific Depot | Marianna | `cd91b32e-56ca-4a14-a7f3-164cf84027dc` | held | HELD | 3.4 |
| [95001090](95001090/README.md) | Lee County Courthouse | Marianna | `aad6a852-1858-4b0e-baca-1d2a9574431d` | held | HELD | 3.0 |
| [98000646](98000646/README.md) | Plummer, John A., House | Marianna | `d844a0e7-cd84-4e89-9a17-b82e91397c1a` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 00001559 Marianna Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000206 Louisiana Purchase Survey Marker — status unmatched, held: site: tier S, never forced into a building footprint
- 77000261 McClintock House — status unmatched, held: no defensible footprint: nearest candidate 33.5m score 6.5
- 96000450 Gen. Robert E. Lee Monument — status unmatched, held: object: tier S, never forced into a building footprint
