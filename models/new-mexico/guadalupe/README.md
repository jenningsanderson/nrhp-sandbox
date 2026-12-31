# Guadalupe County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-guadalupe-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 0, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82003324](82003324/README.md) | Casaus, Jesus M., House | Santa Rosa | `4a6b0121-af06-48b9-b8c6-64b1ffa4c88e` | held | HELD | [{'label': 'Final', 'scores': '1.5/2.0/1.5/3.0/3.0 = 2.2'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.0/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/3.5/3/3/3 = 3.1'}] |
| [84000633](84000633/README.md) | Moise, Julius J., House | Santa Rosa | `de897b1c-4c5f-443f-bb90-321befd60fc8` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.0/2.5/2.0 = 2.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/2.5/2.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2 = 3.0'}] |
| [93000570](93000570/README.md) | Grzelachowski, Alexander, House and Store | Puerto de Luna | `d4287fc9-975d-4337-a5fa-785bea0baf66` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/2.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.0/2.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2 = 3.1'}] |

## Census refs without a sculpt script yet

- 87000890 Guadalupe County Courthouse in Santa Rosa — status unmatched, held: queued rematch: point-in candidate is NAPA Auto Parts 1014m2 pentagon contradicting 1909 rectangular courthouse; identity unresolved, wrong nearest rejected
- 93001206 Abandoned Route 66--Cuervo to NM 156 — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000267 Park Lake Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
