# McIntosh County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-mcintosh-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 1, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [16000368](16000368/README.md) | Zeeland Hall | Zeeland | `93fc2f5b-3aa5-4186-8e50-1637ee3995c9` | held | HELD | 3.4 |
| [80002918](80002918/README.md) | McIntosh County Courthouse | Ashley | `b9a86c76-e142-4e6d-9450-de4fdcfb911a` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 05001141 Wishek City Hall, Old — status unmatched, held: removed from NRHP: Old Wishek City Hall demolished 2011, removal requested 2015 (Text PDF); no model
- 15000807 Ashley Jewish Homesteaders Cemetery — status unmatched, held: site: tier S/site, never forced into a building footprint (Ashley Jewish Homesteaders Cemetery)
- 90001027 St. Andrews Evangelical German Lutheran Church — status unmatched, held: district: tier district, never forced into a single footprint (St Andrews church/schoolhouse district; named church candidate recorded, contributing buildings later)
