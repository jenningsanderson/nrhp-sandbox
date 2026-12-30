# Dillingham County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-dillingham-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 1, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000071](10000071/README.md) | Brooks Camp Boat House | King Salmon | `a0f7dca2-6f83-4620-85a6-8eb0c131e13e` | held | HELD | 3.4 |
| [10000072](10000072/README.md) | Brooks River Historic Ranger Station | King Salmon | `20349d1f-b164-41f8-87b6-d75124992186` | finished | PASS | 3.8 |
| [80004579](80004579/README.md) | St. Nicholas Chapel | Igiugig | `497fe0a6-b20a-498b-b5f4-f618219a6edd` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 86002230 Pilgrim 100B Aircraft — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000016 Aniakchak Bay Historic Landscape District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
