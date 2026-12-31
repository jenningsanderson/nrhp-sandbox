# Nance County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-nance-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000678](13000678/README.md) | Evangelical United Brethren Church | Fullerton | `ab8d851c-ca2d-45a7-b5b6-fe7cfe0c406d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.4'}] |
| [78001706](78001706/README.md) | U.S. Indian Industrial School | Genoa | `1accc957-cd25-425a-8a26-9a2f37826e7c` | held | PASS | 3.8 |

## Census refs without a sculpt script yet

- 04000295 Merrill, Moses, Baptist Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
