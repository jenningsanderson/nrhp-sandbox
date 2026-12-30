# McLean County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-mclean-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 1, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000139](10000139/README.md) | Ingersoll School | Washburn | `ae977a77-001b-4d20-8796-d30bbcfcd1a3` | held | HELD | 3.2 |
| [14000625](14000625/README.md) | Freborg Homestead | Underwood | `570ac867-349d-450c-b970-2bffe80b9e40` | held | HELD | 3.1 |
| [78003079](78003079/README.md) | Soo Line Depot | Wilton | `eaddb6b6-494b-41af-9a8e-7739e636fe93` | held | HELD | 3.2 |
| [82001344](82001344/README.md) | Holy Trinity Ukrainian Greek Orthodox Church | Wilton | `36e2fc70-112f-431f-9ba4-89ee1276073b` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 100004540 Fort Buford Stage Road — status unmatched, held: site tier S: Fort Buford Stage Road, census only, never forced into a building footprint
- 85002987 Former McLean County Courthouse — status unmatched, held: removed: census STATUS Removed (Former McLean County Courthouse); no model
- 87001788 Semevolos Farm — status unmatched, held: unmatched: Semevolos Farm dwelling abandoned at nomination, no Overture footprint within 500m of GIS point; no defensible match
