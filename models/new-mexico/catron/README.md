# Catron County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-catron-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 0, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [87002470](87002470/README.md) | Mogollon Baldy Lookout Cabin | Mogollon Baldy Peak | `e1850317-b0bb-481d-8299-96dc0331f506` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.5/3.0/3.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.0/3.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.4'}] |
| [87002473](87002473/README.md) | Bearwallow Mountain Lookout Cabins and Shed | Bearwallow Park | `476ef085-fc39-4299-93b4-d8c821357fb0` | held | HELD | [{'label': 'Final', 'scores': '2.0/1.5/1.5/2.0/2.0 = 1.8'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2.0/2.5/2.0 = 2.3'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2/2.5/2 = 2.3'}] |
| [87002474](87002474/README.md) | Black Mountain Lookout Cabin | Black Mountain | `066579bf-fe85-458a-a175-2451427517b5` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.0/3.0/2.5 = 2.5'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.0/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.2'}] |

## Census refs without a sculpt script yet

- 87001541 Mogollon Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001567 Socorro Mines Mining Company Mill, Fannie Hill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002471 Mangas Mountain Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002476 El Caso Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
