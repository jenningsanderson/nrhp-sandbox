# Coos County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-coos-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 30 · sculpt scripts: 15 · packages built: 15 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 30, "finished": 10, "held": 5, "queued": 0, "unmatched": 15, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001464](00001464/README.md) | Weeks, William Dennis, Memorial Library | Lancaster | `e108e5b6-1918-4ee4-bd8f-2dba44fc26f0` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [01001353](01001353/README.md) | Wallace Farm | Columbia | `6a36f9f0-2e7c-4211-94ff-f374042c55cd` | held | HELD | [{'label': 'Final', 'scores': '3/4/2/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/2 = 3.20'}] |
| [11000730](11000730/README.md) | Indian Stream Schoolhouse | Pittsburg | `67249237-8e5c-4ef2-b4ad-4a512ac26838` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [15000175](15000175/README.md) | Burgess, George E., School-Notre Dame High School | Berlin | `1083c37c-fa96-41d1-bc3b-f2d94ca9d0a4` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [16000643](16000643/README.md) | Noyes, George Washington, House | Gorham | `0aa474ba-0ed6-4816-be0f-a854dfa15e4a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/2 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [78000213](78000213/README.md) | Mount Washington Hotel | Bretton Woods | `586151a3-cf2b-4172-8662-93213e96fe5b` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}] |
| [79000196](79000196/README.md) | Holy Resurrection Orthodox Church | Berlin | `87601cfc-e29e-4caa-890b-c05b4f8154fe` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [79000197](79000197/README.md) | St. Anne Church | Berlin | `cbcdf925-79b4-41fe-9684-e3476eb1e82e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [80000282](80000282/README.md) | Congregational Church | Berlin | `b81a55ee-77b1-4168-9d11-3a1aae3d047a` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000616](82000616/README.md) | Garland Mill | Lancaster | `ac876c60-48a5-43ce-b6c0-9bdfb424758f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}] |
| [82001673](82001673/README.md) | Tip-Top House | Sargent's Purchase | `c0cf4fb4-0367-4d3f-9f5a-a048b47bf3c6` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [83004089](83004089/README.md) | Stark Union Church | Stark | `667d5b06-e96e-42ef-af5e-02d0d07040de` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [84002804](84002804/README.md) | Philbrook Farm Inn | Shelburne | `b398b035-fae5-4dab-b1ad-913ba39c36e0` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [85001190](85001190/README.md) | Weeks Estate | Lancaster | `f480af94-5bdf-4796-9624-8ac4eeaddd0b` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [86002245](86002245/README.md) | US Post Office--Lancaster Main | Lancaster | `891ca510-c395-46ca-a9ad-b6615a4fec9f` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/4/2 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |

## Census refs without a sculpt script yet

- 02000166 Balsams, The — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000109 Aldrich, Benjamin, Homestead — status unmatched, held: tier B (tranche-notes coos-0): no candidate footprint within 300m of NRHP point; farmstead principal building not identifiable
- 03001284 Meadow Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 04000588 Mountain View House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000142 Waumbek Cottages Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002400 Fabyan Guard Station — status unmatched, held: tier A (tranche-notes coos-0): nearest candidates 70.7-78.5m score 0, no name/size convergence for guard station; no defensible footprint forced
- 100004084 Nansen Ski Jump — status unmatched, held: structure: tier S, never forced into a building footprint
- 100009128 Weeks State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000231 Wilder--Holton House — status unmatched, held: tier B (tranche-notes coos-0): only candidate 285.7m score 0 (67.4m2), no convergence for 226 Main St house
- 76000123 Columbia Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000124 Mount Orne Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000283 Stark Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 82001672 Crawford Depot — status unmatched, held: tier C (tranche-notes coos-1): no candidate footprint within 300m of NRHP point; depot footprint absent/not identifiable off US 302
- 92000631 Mt. Jasper Lithic Source — status unmatched, held: site: tier S, never forced into a building footprint
- 98001145 Martin Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
