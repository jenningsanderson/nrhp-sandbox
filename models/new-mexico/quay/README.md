# Quay County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-quay-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 13, "finished": 0, "held": 4, "queued": 1, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001254](06001254/README.md) | Odeon Theater | Tucumcari | `6b71a901-8dd7-4c4a-8979-360292110031` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [78001819](78001819/README.md) | Richardson Store | Montoya | `a830be86-850f-45f9-823b-726913236492` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2/3.5 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/3.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/3.5 = 3.30'}] |
| [93001210](93001210/README.md) | Blue Swallow Motel | Tucumcari | `3e969a9e-8a70-4b77-aa0c-6684ef7ef723` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/2.5/2.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3/2.5 = 3.00'}] |
| [94001403](94001403/README.md) | Hurley, Arch, Conservancy District Office Building | Tucumcari | `529a6074-ff2a-458b-b6d8-6b4931bd61f5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |

## Census refs without a sculpt script yet

- 06000154 Cactus Motor Lodge — status unmatched, held: queued rematch: named candidate Roadrunner Lodge 282.5m; nearer complex unproven
- 06001259 Glenrio Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011238 Hurley, Arch and Ola, House — status queued, held: matched point-in-footprint but nomination text+photos not digitized; no evidence for form, not invented
- 83004151 Nara Visa School — status unmatched, held: queued rematch: no candidate
- 93001207 Locally Maintained Route 66--Glenrio to San Jon — status unmatched, held: structure: tier S, never forced into a building footprint
- 93001208 State Maintained Route 66--Palomas to Montoya — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000268 Metropolitan Park Bathhouse and Pool Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001395 Route 66, State maintained from Montoya to Cuervo — status unmatched, held: structure: tier S, never forced into a building footprint
- 97001399 Route 66, State maintained from San Jon to Tucumari — status unmatched, held: structure: tier S, never forced into a building footprint
