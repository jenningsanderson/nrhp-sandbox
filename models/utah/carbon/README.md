# Carbon County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-carbon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 20, "finished": 0, "held": 16, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000079](07000079/README.md) | Verde Homestead | Helper | `b0ca71cf-16f3-4809-bdbe-6c051adaecfe` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [08000858](08000858/README.md) | Bryner, Albert and Mariah, House | Price | `9a9ce427-3072-4873-a9a3-42a426ca4032` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [73001861](73001861/README.md) | Hellenic Orthodox Church of the Assumption | Price | `4b709c96-4eec-4871-b674-9616fa3fd99e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [78002651](78002651/README.md) | Notre Dame de Lourdes Catholic Church | Price | `ff47cd80-ddec-46a6-ae20-7fe21f8ea039` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |
| [78002652](78002652/README.md) | Price Municipal Building | Price | `f50ae014-ef5e-4fe4-a955-b4f7cb74265b` | held | HELD | [{'label': 'Final', 'scores': '1/2/1/2/2 = 1.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [78002653](78002653/README.md) | Price Tavern/Braffet Block | Price | `9c55e6e2-0832-4cd7-ab34-3ddcdefb70fa` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [80003894](80003894/README.md) | Millarich, Martin, Hall | Spring Glen | `6522c921-4f1b-4065-9c8c-7d7f1661fd1a` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/4 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/2/4 = 3.00'}] |
| [82004115](82004115/README.md) | Parker and Weeter Block | Price | `5a8c763b-adc7-4825-8a7a-ebd42efa33b6` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/2/4 = 3.00'}] |
| [82004116](82004116/README.md) | Star Theatre | Price | `96d13071-9e85-4c8d-a5c1-5871ec4c4c75` | held | HELD | [{'label': 'Final', 'scores': '2/1/1/2/2 = 1.60'}, {'label': 'Re-Judge', 'scores': '2/2/2/2/2 = 2.00'}] |
| [82004117](82004117/README.md) | Topolovec Farmstead | Spring Glen | `bc6c5196-e80c-4ddd-9e65-c97bfd6910c2` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [86000722](86000722/README.md) | Loofbourow, James W. and Mary K., House | Price | `e2974bfd-8873-4831-8db0-e4a698e78783` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [89001995](89001995/README.md) | US Post Office--Helper Main | Helper | `ab3a228e-416b-43df-84b2-7e2fbcd6a89e` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/2/4 = 2.60'}] |
| [89001998](89001998/README.md) | US Post Office--Price Main | Price | `9f21df6f-74e2-4084-a0b1-91fdd688637c` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '2/2/2/2/4 = 2.40'}] |
| [92001058](92001058/README.md) | Harmon, Oliver John, House | Price | `82c1a94b-ed59-40d6-8d52-84ca27f4874a` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/2/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [99000618](99000618/README.md) | Manina, Camillo, House | Spring Glenn | `7d4d149f-f885-4fc5-8a82-f681caed0e3c` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/2/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/2/2 = 3.00'}] |
| [99000619](99000619/README.md) | Clerico Commercial Building | Spring Glen | `48290f54-9217-4c4e-aad4-238940f650eb` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |

## Census refs without a sculpt script yet

- 08000383 Price Main Street — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001978 Great Hunt Panel Site, The — status unmatched, held: site: tier S, never forced into a building footprint
- 68000057 Desolation Canyon — status unmatched, held: site: tier S, never forced into a building footprint
- 79002491 Helper Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
