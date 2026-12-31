# Davis County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-davis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 69 · sculpt scripts: 60 · packages built: 60 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 69, "finished": 16, "held": 44, "queued": 0, "unmatched": 9, "publishableRefs": 16}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001482](03001482/README.md) | Porter, Nathan T. and Anna, House | Centerville | `adb613e0-ce04-4d82-808a-bb55590bc937` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [05000595](05000595/README.md) | Eldredge, James and Jane, House | West Bountiful | `97e6c6ec-e671-47b0-b9ca-b8ebe67586c8` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/3 = 2.80'}] |
| [05001289](05001289/README.md) | Ford, Joseph N. and Algie, House | Centerville | `8cefdd12-91a0-44e8-8323-6077a27ab5be` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [05001632](05001632/README.md) | Smith, Thomas J. and Amanda N., House | Kaysville | `5ad98bef-8c4a-41d9-87d8-cb7a840b02df` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [06000232](06000232/README.md) | First National Bank of Layton | Layton | `37486a35-0d33-4b0e-ab89-788dd3d48f1d` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [07000077](07000077/README.md) | Mills--Hancock House | Centerville | `d5943b8c-0392-4c3e-a9a9-8d3526bddb44` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [100001979](100001979/README.md) | Layton Oregon Short Line Railroad Station | Layton | `48aa4a60-0391-4afe-9295-ddf9c791464f` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/4 = 3.80'}] |
| [100002273](100002273/README.md) | Ron's Phillips 66 Service Station | Centerville | `53666102-678d-4ebc-8c2f-f5e3efa6d407` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/2/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/4 = 3.60'}] |
| [100004476](100004476/README.md) | Kaysville City Hall | Kaysville | `84702f89-0185-48d0-ab18-07145f9c2a3b` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [100006718](100006718/README.md) | Cheney, Leroy and Alice, House | Centerville | `a5d9b0ae-843b-46aa-bf5b-13b200bfc7d9` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |
| [100009316](100009316/README.md) | Leonard–Taylor House | Farmington | `6832c9ef-e197-4fc1-bc1a-14f4dc72427d` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |
| [100011518](100011518/README.md) | Burns-Wood House | Farmington | `73d57ed6-3c76-4558-b9b4-02880e77dfa1` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [100011530](100011530/README.md) | Chaffin, Henry and Leatha, House | Farmington | `4f1a4f3b-f2d8-49db-8fac-565c9ddce272` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [100011532](100011532/README.md) | Van Fleet, Elias and Lucy, House | Farmington | `cf1076c4-9651-4e46-9ee8-7d61cf11bfe8` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [100011544](100011544/README.md) | Miller, William H. and Helen, House | Farmington | `9b8e021d-2ee9-41b3-84b3-fa903d8aca5f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [100011545](100011545/README.md) | Van Fleet, Elias and Mary Ann, House | Farmington | `8a55bafa-b248-4cbe-8277-47d78d3fb9aa` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [100011546](100011546/README.md) | Smith, Jesse Wells and Miriam, House | Farmington | `91840e88-939d-49b4-a8d8-99b753a34b9f` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |
| [15000130](15000130/README.md) | Hill, Joseph and Ann, Cabin | Layton | `0a4b7543-757b-4c80-9487-9327c0f85cf3` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [16000123](16000123/README.md) | Smoot Dairy Farmhouse | Centerville | `2df946ce-9f4e-4641-8303-681be7ebe3d4` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/2/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/4 = 3.80'}] |
| [76001813](76001813/README.md) | Bountiful Tabernacle | Bountiful | `9b80e740-8bcc-414d-a901-ec6bc69df57e` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [77001303](77001303/README.md) | Richards House | Farmington | `bec5cb5f-7517-4d46-a591-3bb89e38733c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [78002655](78002655/README.md) | Adams, Joseph, House | Layton | `f679bbbd-2887-4992-8b8e-6cc9a507b10c` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [78002656](78002656/README.md) | Farmer's Union Building | Layton | `d1187db1-e2cc-4e1d-aacc-4f924c106fd2` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/2 = 3.20'}] |
| [80003896](80003896/README.md) | Randall, Melvin Harley, House | Centerville | `a3251257-2bd4-4b28-acec-3a55ebd74499` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [80003897](80003897/README.md) | Blood, Henry, House | Kaysville | `540cea1a-3a28-489c-a2ac-81fd6e5b35b8` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82004118](82004118/README.md) | Green, James, House | Bountiful | `123788f7-305f-4ab5-bb19-bcfe38a28930` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [82004120](82004120/README.md) | Barnes, John George Moroni, House | Kaysville | `684f091b-7963-46b8-988b-ade1cd85fff8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [82004121](82004121/README.md) | Barnes, John R., House | Kaysville | `46842567-f626-4e89-b7b2-a6a539455252` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [82004122](82004122/README.md) | Layton, George W., House | Layton | `12fc7e90-a020-48b7-b73c-65762d67d44d` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [82004123](82004123/README.md) | Layton, John Henry, House | West Layton | `9451086a-76f0-4fc9-aaa5-845849873af2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [83004401](83004401/README.md) | Tingey, Thomas, House | Centerville | `0d44cf59-0ca8-4d84-a3f0-7a60068bb3eb` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [83004402](83004402/README.md) | Fielding Garr Ranch | Antelope Island | `72c19435-df52-4935-bb20-7b0c1c4be352` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}] |
| [84002172](84002172/README.md) | Capener, William, House | Centerville | `108cce13-595b-4e39-b8e3-c219c75a5e59` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [85000686](85000686/README.md) | Farmington Tithing Office | Farmington | `8d60fd15-87db-47ae-83fa-440a19affe8e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85001141](85001141/README.md) | Haight, Hector C., House | Farmington | `1b0487d3-3811-4b8a-af89-1b3a2c196b7e` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [85003051](85003051/README.md) | Wilcox, James D., House | Farmington | `f017fa92-56ac-404d-aabb-605aeef3357e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [91001819](91001819/README.md) | VanFleet Hotel | Farmington | `8400273a-88b4-4ed9-ab3d-d04872dab55e` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.20'}] |
| [95000416](95000416/README.md) | Knowlton, George Quincy, House | Farmington | `0bd3bde3-3295-4f59-bacb-1cf04bb116f2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [96000316](96000316/README.md) | Whitaker, Thomas and Elizabeth Mills, House | Centerville | `2436b8d3-28f8-444f-95d3-717dddddec10` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '2/3/3/3/3 = 2.80'}] |
| [96000721](96000721/README.md) | Stewart, LeConte, House | Kaysville | `0c855572-e899-44e5-9017-b6df21ac0655` | held | HELD | [{'label': 'Final', 'scores': '4/3/2/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/2/4/3 = 3.20'}] |
| [97001309](97001309/README.md) | Barnard--Garn--Barber House | Centerville | `0688a3ad-e173-4b15-a590-c5cf304e077d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/2/3 = 2.60'}] |
| [97001310](97001310/README.md) | Brandon, Thomas and Margaret, House | Centerville | `b56b90d1-c7ac-4832-8c3f-3c8098a61e0e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [97001311](97001311/README.md) | Deuel, Osmyn and Emily, House | Centerville | `3d552f77-baa4-40ac-8efc-269dd344c565` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/3 = 3.40'}] |
| [97001312](97001312/README.md) | Duncan, John, Harriet, and Eliza Jennett, House | Centerville | `430d19a1-b5ab-4044-8f9b-785e8f8e441f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [97001313](97001313/README.md) | Ford--Rigby House | Centerville | `fde75b43-86c6-4803-a3f2-f4bacb4a990c` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [97001314](97001314/README.md) | Harris--Tingey House | Centerville | `915cdb18-5443-4ad4-8e31-d38e3cacd6b7` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [97001315](97001315/README.md) | Holland--Smith--Brown House | Centerville | `bd1f0ca4-de78-4dba-b26d-e5a67e08bfd2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [97001316](97001316/README.md) | Kilbourn--Leak House | Centerville | `aa255876-1644-4702-821e-ea901a1c8029` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [97001317](97001317/README.md) | Porter, Nathan and Rebecca Cherry and Eliza Ford, Farmstead | Centerville | `d2ec2225-040b-4a15-9a7a-8f1b962dff35` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [97001318](97001318/README.md) | Rich--Steeper House | Centerville | `fa1387de-0d31-46ef-96e2-8b3e29ca91d2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [97001319](97001319/README.md) | Roberts, B.H., Louisa Smith and Cecilia Dibble, House | Centerville | `78f5abae-b337-4ecb-8c5a-768d1565b6ef` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [97001320](97001320/README.md) | Smith--Larsen House | Centerville | `e2dcf369-f113-42ba-9987-1bf94bd0f15d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/2/3 = 2.80'}] |
| [97001321](97001321/README.md) | Streeper, William Henry and Mary, House | Centerville | `c6f01d1e-f97d-4202-904e-9ee9867cf637` | finished | PASS | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/3 = 3.60'}] |
| [97001322](97001322/README.md) | Thurston--Chase Cabin | Centerville | `76bfe30f-d3d7-444e-9e19-9a4d7641b3c6` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [97001323](97001323/README.md) | Walton, Franklin and Amelia, House | Centerville | `184a22c2-e27d-42fb-9644-0e6261f292c9` | held | HELD | [{'label': 'Final', 'scores': '4/3/2/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}] |
| [97001324](97001324/README.md) | Young Men's Hall--Tingey House | Centerville | `2f6dc984-cfbf-4d1b-a55b-2b2ae2c3227a` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/4/3 = 3.00'}] |
| [97001325](97001325/README.md) | Taylor, John W., Janet (Nettie), and May Rich, House | Farmington | `3cf98795-50a3-4cfc-a3e5-a9271794b093` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [98000639](98000639/README.md) | Harris, Thomas and Caroline, House | Centerville | `4af150eb-088a-4f94-a83b-4ccfd5033cbf` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/2/3 = 2.80'}] |
| [99000846](99000846/README.md) | Stayner--Steed House | Farmington | `45b16023-7d9b-48fa-b20b-43d463f07a45` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}] |
| [99000847](99000847/README.md) | Atkinson, James and Hannah, House | Woods Cross | `7fcc4602-ce2c-4426-985b-72594a8379f9` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/2/4/3 = 2.80'}] |

## Census refs without a sculpt script yet

- 03000158 West Bountiful Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001194 Bountiful Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001980 Salt Lake South East and North West Base Monuments (Salt Lake Base Line) — status unmatched, held: object: tier S, never forced into a building footprint
- 100011169 Building 225-Airplane Repair Hangar — status unmatched, held: Extant listed 1942 barrel-vault airplane repair hangar (5875 Southgate Ave, Hill AFB, ~13 acres, roof 40 to 90+ ft) but zero Overture 2026-12-16.0 candidates; verified absent from overture-utah-buildings.json (308,577 buildings) within 800 m of NRHP point and wiki coords - Hill AFB absent from Overture. No defensible footprint, no model.
- 11000756 Farmington Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000883 Lagoon Carousel — status unmatched, held: structure: tier S, never forced into a building footprint
- 12000884 Lagoon Flying Scooter — status unmatched, held: structure: tier S, never forced into a building footprint
- 12000885 Lagoon Roller Coaster — status unmatched, held: structure: tier S, never forced into a building footprint
- 94001208 Clark Lane Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
