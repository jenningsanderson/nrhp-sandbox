# Sierra County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-sierra-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 16, "finished": 2, "held": 6, "queued": 0, "unmatched": 8, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [90000141](90000141/README.md) | US Post Office--Truth or Consequences Main | Truth or Consequences | `61458dc6-1dda-4c09-9bb2-2ad1c984fec6` | finished | PASS | [{'label': 'Final', 'scores': '2/2.5/2/2.5/3.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [93000254](93000254/README.md) | Hillsboro High School | Hillsboro | `a4e121cf-3c31-4ac1-ae44-ae251b2e5a18` | held | HELD | [{'label': 'Final', 'scores': '1.5/2/2/3/2 = 2.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [95000460](95000460/README.md) | Alert--Hatcher Building | Hillsboro | `8bf2784c-e403-4837-aa98-bc63058f98ad` | held | HELD | [{'label': 'Final', 'scores': '0.5/1/1/2/2 = 1.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [95000461](95000461/README.md) | Bucher, William H., House | Hillsboro | `35eed28e-9671-4f6e-a4a5-0c5f1fc78f2f` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2/2/2.5 = 2.30'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3.5/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [95000462](95000462/README.md) | Robins, Will M., House | Hillsboro | `17e3d387-c4bf-43c1-a2ed-595e768ea004` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/3/2.5/2.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [95000463](95000463/README.md) | Meyers House | Hillsboro | `8ba6911c-1bd1-4d8a-a6c2-6021d70cda7c` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/1.5/3 = 2.50'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3.5/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [95000464](95000464/README.md) | Webster, John M., House | Hillsboro | `30ef1178-0d2e-4bef-9f46-6ffd39b3bdcf` | held | HELD | [{'label': 'Final', 'scores': '2/2/1.5/2.5/2.5 = 2.10'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [95000465](95000465/README.md) | Miller, George Tambling and Ninette Stocker, House | Hillsboro | `caa3f630-06b6-44c6-aee3-d4c512c35f83` | finished | PASS | [{'label': 'Final', 'scores': '2.5/2.5/2.5/2/3.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 03001546 Tingley, Carrie, Hospital Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000409 Hot Springs Bathhouse and Commerical Historic District in Truth or Consequences — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79001555 Percha Diversion Dam — status unmatched, held: site: tier S, never forced into a building footprint
- 79001556 Elephant Butte Dam — status unmatched, held: site: tier S, never forced into a building footprint
- 87002475 Hillsboro Peak Lookout Tower and Cabin — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000459 Sullivan, Cornelius, House — status unmatched, held: queued rematch: top candidate is Hillsboro High School footprint reassigned; no plausible Sullivan footprint remains
- 96001616 Elephant Butte Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000731 Percha Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
