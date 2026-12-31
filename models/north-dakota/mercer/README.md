# Mercer County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-mercer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 2, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000625](05000625/README.md) | St. Paul's Lutheran Church | Hazen | `b2a1f5b4-8aa2-417b-a7c9-ee1266d6e24e` | finished | PASS | 3.6 |
| [92000344](92000344/README.md) | Krause, Fred, House | Hazen | `db54ef92-3ba1-400a-8478-a7d107afccde` | finished | PASS | 3.5 |
| [97001200](97001200/README.md) | Beulah School | Beulah | `aa161ea6-f392-4049-8d42-5906f4fc520c` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 01000428 Knife River Bridge near Stanton — status unmatched, held: structure: tier S, Knife River Bridge, never forced into building footprint
- 66000600 Big Hidatsa Village Site — status unmatched, held: site: Big Hidatsa Village Site, tier S/site, no building model
- 86002800 Fort Clark Archeological District — status unmatched, held: site/district: Fort Clark Archeological District, tier S/site, polygon-overlap candidate rejected
