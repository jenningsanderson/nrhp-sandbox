# McLeod County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-mcleod-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 0, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77001507](77001507/README.md) | Hutchinson Carnegie Library | Hutchinson | `de2f0e49-bae7-4083-8d6b-ea3f7e601903` | held | HELD | 3.0 |
| [82002988](82002988/README.md) | Winsted City Hall | Winsted | `37f9061b-1e70-4af2-adf6-4fa3098afc06` | held | HELD | 2.8 |
| [84001620](84001620/README.md) | McLeod County Courthouse | Glencoe | `2542ee30-c212-4698-911c-70e26f7e0b74` | held | HELD | 2.6 |
| [85001771](85001771/README.md) | Goodnow, Merton S., House | Hutchinson | `be0b02f3-3a1d-4d27-9246-9a6d15dfec11` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 09000622 Komensky School — status unmatched, held: building unmatched: nearest candidate 107m score0
- 12000460 Merrill, Harry, House — status unmatched, held: building unmatched: candidates 159-183m score0
- 12000872 Glencoe Grade and High School — status unmatched, held: building unmatched: no school-scale footprint among candidates
