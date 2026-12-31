# Chickasaw County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-chickasaw-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 0, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001593](78001593/README.md) | Houston Carnegie Library | Houston | `595e30a3-fc6b-4e43-ac01-2080e72d0d14` | held | HELD | 3.4 |
| [82003097](82003097/README.md) | Judge Bates House | Houston | `ebe3723b-793f-4993-92d8-a91921b7c085` | held | HELD | 3.4 |
| [87000733](87000733/README.md) | Merchants and Farmers Bank Building | Okolona | `913261e5-1f21-4165-8737-116c9a2b7c1a` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 01001561 Okolona Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02000853 Okolona College — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000300 Houston Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002203 Elliott-Donaldson House — status unmatched, held: no footprint at NPS/wiki point; two large candidates east of Church St indistinguishable by nomination form/address
