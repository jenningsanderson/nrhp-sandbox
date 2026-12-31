# Hidalgo County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-hidalgo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001547](03001547/README.md) | Lordsburg--Hidalgo County Library | Lordsburg | `a501f774-fc53-4080-9977-0e215d22fd05` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.4'}] |
| [15000606](15000606/README.md) | Lordsburg High School | Lordsburg | `65a2fb11-1b8f-41f2-8b58-1daaba07987e` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/1.5/3.0/2.5 = 2.3'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/2.5 = 3.2'}] |
| [87000897](87000897/README.md) | Hidalgo County Courthouse | Lordsburg | `875d6250-fbff-4c7c-9b3e-01a5624ea4bd` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/2.0/3.0/3.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |

## Census refs without a sculpt script yet

- 73001141 Shakespeare Ghost Town — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
