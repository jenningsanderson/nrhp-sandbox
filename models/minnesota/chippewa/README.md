# Chippewa County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-chippewa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 1, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000726](77000726/README.md) | Budd, Charles H., House | Montevideo | `a3ef9fd4-9293-416d-8240-1b96561b5bd3` | held | HELD | 3.3 |
| [82002938](82002938/README.md) | Montevideo Carnegie Library | Montevideo | `5f5de005-cc19-4fba-a84d-a528b184a71c` | held | HELD | 3.1 |
| [88002079](88002079/README.md) | Chicago, Milwaukee and St. Paul Depot | Montevideo | `226ed86d-c4ea-46a2-8fc3-559c45c6d946` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 100002501 Maynard State Bank — status unmatched, held: no defensible footprint: nearest candidate 9.7m score 30.3
- 74001010 Swensson, Olof, Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000727 Chippewa County Bank — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 85002558 Gippe, Henry, Farmstead — status unmatched, held: no candidate footprint within 300m of NRHP point
- 86001344 Weaver, Julian A., House — status unmatched, held: no defensible footprint: nearest candidate 35.4m score 4.6
