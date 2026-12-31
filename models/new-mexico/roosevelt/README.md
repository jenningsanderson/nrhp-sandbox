# Roosevelt County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-roosevelt-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 6, "finished": 2, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001479](04001479/README.md) | Midway Service Station | Kenna | `a543cd25-51b9-4859-9319-d66af4ea17c5` | held | HELD | [{'label': 'Final', 'scores': '2.0/2.0/2.0/3.0/3.0 = 2.4'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.5/3.0/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3/3 = 3.1'}] |
| [08001136](08001136/README.md) | Roosevelt County Courthouse | Portales | `c2f7cb12-c146-492c-a4d6-1e3f6c6884e3` | finished | PASS | [{'label': 'Final', 'scores': '3.5/1.5/1.5/3.5/4.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.5 = 3.7'}] |
| [84000635](84000635/README.md) | Bank of Portales | Portales | `a63d045e-58ca-4f0c-8e9a-70c534c679c8` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/2.5/3.0/3.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.4'}] |
| [88001558](88001558/README.md) | Administration Building | Portales | `db9653bc-3817-48d9-8237-321e478b46df` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.0/3.0/3.0 = 2.5'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.5/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/3 = 3.1'}] |
| [90000140](90000140/README.md) | US Post Office--Portales Main | Portales | `fc068f96-0802-4eb9-a71f-1b3d5b2181a2` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.0/2.0/3.0/3.5 = 2.7'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |

## Census refs without a sculpt script yet

- 100003218 Davis Mercantile — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
