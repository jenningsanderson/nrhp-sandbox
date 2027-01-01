# Johnston County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-johnston-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 3, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [71000662](71000662/README.md) | White House of the Chickasaws | Emet | `4a566ef8-5680-446c-904c-d6f1e1da3f28` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [75001565](75001565/README.md) | Tishomingo City Hall | Tishomingo | `e7b67033-5996-4b55-bebf-58c2bb39fa68` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |
| [81000464](81000464/README.md) | Poe, Bessie, Hall | Tishomingo | `1ba2c7ea-2dd9-442a-a9a0-10dd3cf7d951` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [94000489](94000489/README.md) | Tishomingo Armory | Tishomingo | `a0b2dd22-0527-41b2-8098-eddfaf9a74e9` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 71000663 Chickasaw National Capitols — status unmatched, held: no candidate footprint within 300m of NRHP point
