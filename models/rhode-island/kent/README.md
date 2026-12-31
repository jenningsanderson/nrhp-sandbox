# Kent County, Rhode-Island — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `rhode-island-kent-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 75 · sculpt scripts: 47 · packages built: 0 · package failures: 0 · census refs without sculpt: 28
- Index counts: `{"entries": 75, "finished": 9, "held": 38, "queued": 0, "unmatched": 28, "publishableRefs": 9}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000551](00000551/README.md) | Rice City Historic District (Boundary Increase) | Coventry | `172b016d-4ff7-4120-ac50-8ab25620d19c` | held | HELD | 3.2 |
| [04000377](04000377/README.md) | Royal Mill Complex | West Warwick | `0d785502-d564-4826-977b-ea3b63cba01f` | held | PASS | 3.7 |
| [05000582](05000582/README.md) | Centreville Mill | West Warwick | `142db43b-1c68-485d-b0f4-63dbcf2a3234` | held | PASS | 3.7 |
| [05001296](05001296/README.md) | Pawtuxet Valley Dyeing Company | Coventry | `ab99515e-5182-4e5e-a396-0c74d3ce7107` | held | HELD | 3.3 |
| [07000761](07000761/README.md) | Harris Mill | Coventry | `a0294b44-4e87-4d0a-a701-4345277fecb6` | held | PASS | 3.6 |
| [08000716](08000716/README.md) | William B. Spencer House | West Warwick | `03e0e9ea-9efe-432b-a805-86f699c81e48` | held | held | — |
| [11000207](11000207/README.md) | Spencer-Shippee-Lillbridge House | East Greenwich | `27a54bf0-40fb-49c3-acb3-4184b6c50837` | held | held | — |
| [14001077](14001077/README.md) | Cedar Hill | Warwick | `31a5c4fd-8aae-448f-a24e-2b7de2f2b264` | held | held | — |
| [70000012](70000012/README.md) | Armory of the Kentish Guards | East Greenwich | `11c535cb-dd40-4bdf-89b7-5e1061c83b34` | held | held | — |
| [70000013](70000013/README.md) | Kent County Courthouse | East Greenwich | `af6a2b18-597a-4959-9dd1-d35b70d58e7f` | held | held | — |
| [71000013](71000013/README.md) | John Waterman Arnold House | Warwick | `a5778014-1e04-48ac-b2e4-4cda77d58e9f` | held | held | — |
| [71000014](71000014/README.md) | Gen. Nathanael Greene Homestead | Coventry | `cae454ce-40ed-4563-ac6d-927c0044d5ce` | held | held | — |
| [71000015](71000015/README.md) | Christopher Rhodes House | Warwick | `4decaf79-94e5-425e-93dd-d1723cd0f261` | held | held | — |
| [71000016](71000016/README.md) | Gen. James Mitchell Varnum House | East Greenwich | `05bf22cb-2ac2-4ee6-92b3-03d939ca90e0` | held | held | — |
| [71000017](71000017/README.md) | Whitmarsh, Col. Micah, House | East Greenwich | `0164152c-4259-4a95-bb93-adfa9057b745` | held | held | — |
| [72000019](72000019/README.md) | Pontiac Mills | Warwick | `ea2c3f55-95e8-4971-972b-a1dfbad34bfc` | held | held | — |
| [73000049](73000049/README.md) | Clapp, Silas, House | West Warwick | `c4adee0c-2aa6-4897-bd89-1078036ae6fc` | held | held | — |
| [73000051](73000051/README.md) | Windmill Cottage | East Greenwich | `ff9481e0-640d-40c9-b955-1992b02b566e` | held | held | — |
| [74000038](74000038/README.md) | Greene-Bowen House | Warwick | `38821ac3-cde9-45c0-bd2c-7b4eb38fbb48` | held | held | — |
| [74000039](74000039/README.md) | Paine House | Coventry | `6ab68396-afe4-4517-8c17-0787649cae81` | held | held | — |
| [74000040](74000040/README.md) | Waterman Tavern | Coventry | `db09c3b2-a171-46d9-b2a5-7c37eeb0eee2` | held | held | — |
| [74000053](74000053/README.md) | Lippitt Mill | West Warwick | `4335e7a2-423c-44d2-8ed9-ddc11c5143b5` | held | held | — |
| [78000060](78000060/README.md) | Stephen Allen House | West Greenwich | `180434a0-3a30-4f28-9f88-a86cc1852d98` | held | PASS | 3.6 |
| [78000062](78000062/README.md) | Crompton Free Library | West Warwick | `d64ecad4-9588-411f-9017-dcd055486013` | finished | PASS | 3.5 |
| [78000063](78000063/README.md) | Caleb Greene House | Warwick | `c60a276f-760b-450e-b122-3d4e059577e9` | held | HELD | 3.0 |
| [78000065](78000065/README.md) | St. Mary's Church and Cemetery | Crompton | `2ec2e451-bcca-4e03-8142-9b0a8925e6b9` | held | PASS | 3.5 |
| [78000066](78000066/README.md) | West Greenwich Baptist Church and Cemetery | West Greenwich Center | `16ddec36-cad8-4ba1-a58b-b1ba87b09eb0` | finished | PASS | 3.7 |
| [80000076](80000076/README.md) | Isaac Bowen House | Coventry | `4b65a147-13a3-4a39-b252-4d7873ab15cd` | held | HELD | 3.4 |
| [80000079](80000079/README.md) | Warwick City Hall | Warwick | `cbf4097a-2dfb-45d1-b704-a382fb830ba3` | held | PASS | 3.5 |
| [80000080](80000080/README.md) | William Waterman House | Coventry | `5a9f1220-7fe3-431b-b9af-24ac567d7157` | held | HELD | 3.3 |
| [83000165](83000165/README.md) | Budlong Farm | Warwick | `4b375408-01de-4845-9043-8b827e0b416c` | held | PASS | 3.5 |
| [83000167](83000167/README.md) | Gardiner, Capt. Oliver, House | Warwick | `0f62d40e-d5ab-4aad-8596-eba2331ffe88` | finished | PASS | 3.5 |
| [83000168](83000168/README.md) | Gorton, Caleb, House | Warwick | `28ba70d6-4077-41cc-a623-87ed02aa5e5a` | finished | PASS | 3.7 |
| [83000169](83000169/README.md) | Greene, Moses, House | Warwick | `ea45bc31-6b56-49cb-b285-be0a15a6ec92` | held | HELD | 3.2 |
| [83000170](83000170/README.md) | Greene, Peter, House | Warwick | `ca144a81-e04b-4e83-9245-fead93e33565` | held | HELD | 3.3 |
| [83000171](83000171/README.md) | Greene, Richard Wickes, House | Warwick | `ae1f72d7-be1d-4ccc-9813-138988854cab` | finished | PASS | 3.5 |
| [83000172](83000172/README.md) | Greene-Durfee House | Warwick | `de0d361f-dc3f-420e-84a4-1251073cafb6` | held | HELD | 3.4 |
| [83000174](83000174/README.md) | Indian Oaks | Warwick | `c655ba91-2064-48d0-9642-564b84c71b1d` | held | HELD | 3.2 |
| [83000175](83000175/README.md) | Rhode Island State Airport Terminal | Warwick | `03104e4b-5ae9-41a5-b630-06e30c16586f` | held | HELD | 3.2 |
| [83000176](83000176/README.md) | Waterman, John R., House | Warwick | `248f8926-e5bc-48c9-9228-7bb311803f77` | held | PASS | 3.7 |
| [84001864](84001864/README.md) | Knight Estate | Warwick | `e75ac35d-5c46-4c19-9208-f4635e07549a` | held | PASS | 3.6 |
| [84001880](84001880/README.md) | Valley Queen Mill | West Warwick | `222b7041-f485-4152-a89a-d1791f5c9c44` | finished | PASS | 3.6 |
| [87000997](87000997/README.md) | Briggs, Joseph, House--Coventry Town Farm | Coventry | `8b85935f-f181-41a8-b53a-a06e75b6b027` | finished | PASS | 3.7 |
| [93000425](93000425/README.md) | West Winds | West Warwick | `e3a07ed7-b154-4c52-b887-a2453f570549` | held | PASS | 3.5 |
| [93001182](93001182/README.md) | Wilson--Winslow House | Coventry | `dccdcf7d-1184-4750-b72b-5087f8c4d463` | finished | PASS | 3.6 |
| [95001266](95001266/README.md) | Weaver, Clement--Daniel Howland House | East Greenwich | `3313de27-0229-42f9-ae28-182626101fd5` | finished | PASS | 3.5 |
| [97000318](97000318/README.md) | District Four School | Warwick | `3528557f-7425-4010-82c9-b089c358b68a` | held | PASS | 3.5 |

## Census refs without a sculpt script yet

- 01001157 Massie Wireless Station — status unmatched, held: tier C merged: nearest footprint is museum-complex mass far larger than station; no defensible separate footprint
- 02000231 Read School — status unmatched, held: tier C missing: 18x24ft school, nearest candidate much larger neighbour; no size/identity convergence
- 03000517 Briggs, Richard, Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000577 Crompton Mill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001151 Greenwich Mills — status unmatched, held: tier C fragmented: all candidates small fragments, none is Finishing Mill/Weave Shed main building
- 07000891 Greene, Christopher Rhodes, House — status unmatched, held: tier C: no Overture candidates for record
- 09001290 Hopkins Hollow Village — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000770 Anthony Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011595 Arctic Mill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000018 Gaspee Point — status unmatched, held: site: tier S, never forced into a building footprint
- 73000050 Pawtuxet Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000036 East Greenwich Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000037 Forge Farm — status unmatched, held: complex: zero candidates; footprint search centred on main house needed
- 78000061 Arkwright Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000064 Interlaken Mill Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000078 Rice City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000166 Elizabeth Spring — status unmatched, held: site: tier S, never forced into a building footprint
- 83000173 Hopelands — status unmatched, held: tier B complex: top candidates are school/outbuilding-scale, none converges with main house; NPS photos wrong property; rematch needed
- 83000177 Wickes, Oliver A., House — status unmatched, held: tier A footprint gap: extant house documented, all candidates 166m+ south, none defensible
- 84001833 Apponaug Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84001834 Buttonwoods Beach Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84001861 Forge Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003161 Fry's Hamlet Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000994 Cowesett Pound — status unmatched, held: structure: tier S, never forced into a building footprint
- 87001064 South Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000167 Tillinghast Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000268 Warwick Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 88000269 Conimicut Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
