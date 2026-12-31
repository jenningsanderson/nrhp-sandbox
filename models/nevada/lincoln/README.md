# Lincoln County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 3, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000820](02000820/README.md) | 1938 Lincoln County Courthouse | Pioche | `df30aded-74d9-47a8-b951-ad0c1012ecff` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/3.5/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/4/3/3.5/3 = 3.40'}] |
| [100002070](100002070/README.md) | Pioche Firehouse | Pioche | `d9c033df-c78b-48f4-9a80-2c3fbc127bab` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/2.5/4.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/4.5 = 3.30'}] |
| [100009942](100009942/README.md) | Gem Theater | Pioche | `db3e835e-f8a0-4f8a-bb00-4de318e63d1f` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4.5 = 3.80'}] |
| [74001146](74001146/README.md) | Caliente Railroad Depot | Caliente | `24592d02-53dc-428a-ba8a-ea82c5de5c1c` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/3 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/4/2.5 = 3.20'}] |
| [78001724](78001724/README.md) | Lincoln County Courthouse | Pioche | `589118ce-eb5f-4f08-8855-6dd2ee556a10` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/2.5/4 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [84002074](84002074/README.md) | Brown's Hall-Thompson's Opera House | Pioche | `3ce79180-e84f-4e88-988d-c2847c37ec01` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |

## Census refs without a sculpt script yet

- 08000510 Smith Hotel--Cornelius Hotel — status unmatched, held: no defensible footprint: nearest candidate 463.8m from NRHP point
- 72000765 Bristol Wells Town Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
