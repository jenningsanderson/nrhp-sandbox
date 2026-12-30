# Sussex County, Delaware — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `delaware-sussex-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 135 · sculpt scripts: 24 · packages built: 24 · package failures: 0 · census refs without sculpt: 111
- Index counts: `{"entries": 135, "finished": 13, "held": 11, "queued": 33, "unmatched": 78, "publishableRefs": 13}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001259](100001259/README.md) | Dinker-Irvin Cottage | Bethany Beach | `89ced6e3-ae56-46d4-8a80-b6bd6f77828d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/3.5 = 3.6'}] |
| [100002658](100002658/README.md) | Godwin School | Millsboro | `66c7212d-ef9b-4b08-b34b-885b55e87271` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [100004083](100004083/README.md) | Allen, Richard, School | Georgetown | `13665b3b-a5ac-4eed-9fc4-cbd67df2f282` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/4.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.7'}] |
| [100009498](100009498/README.md) | Prospect A.M.E. Church | Georgetown | `960c3cd2-c630-4060-b8b7-b3267112e543` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.0/2.5/3.5 = 2.5'}, {'label': 'Re-Judge', 'scores': '2.5/2.0/2.5/3.0/3.5 = 2.7'}] |
| [100011239](100011239/README.md) | Isaacs & Sons Cold Storage Building | Georgetown | `d58e213f-1191-4125-82b8-66a0f6616fd6` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/3.5/3.5/3.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [14000551](14000551/README.md) | Burton-Blackstone-Carey Store | Millsboro | `3b56513a-cd3e-4e12-91eb-455171e10be7` | held | HELD | [{'label': 'Final', 'scores': '4.0/3.5/3.0/3.0/2.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/3.5/2.5 = 3.5'}] |
| [15000220](15000220/README.md) | Hebron Methodist Protestant Church and Cemetery | Georgetown | `d4f66e4f-e8f5-4cfb-b4e8-6c87b7ec2656` | finished | PASS | [{'label': 'Final', 'scores': '4.5/4.5/4.0/4.5/3.5 = 4.2'}] |
| [71000235](71000235/README.md) | Prince George's Chapel | Dagsboro | `c31b5b1b-a554-4709-a3b1-fa59bb1992e9` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.0/4.0 = 3.6'}] |
| [71000236](71000236/README.md) | Old Sussex County Courthouse | Georgetown | `2abb47de-7779-4b3a-83d8-47310d68e2be` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/4 = 3.8'}] |
| [72000297](72000297/README.md) | Old Christ Church | Laurel | `69a0df45-46dd-448f-bc29-d65164bc0ea2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/4.5 = 3.9'}] |
| [72000300](72000300/README.md) | Abbott's Mill | Milford | `718ba1b1-35ae-4aca-9a8f-ade922827f51` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3.5/2 = 2.7'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [73000558](73000558/README.md) | Draper-Adkins House | Milton | `a7b05576-f9f5-419e-b797-4d29f7527a2b` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/3.5/4/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/4.0/2.5 = 3.5'}] |
| [73000559](73000559/README.md) | Hazzard House | Milton | `3310b69f-7144-4f51-8550-6329c2e3acef` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.5/3.5/2.0 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [75000545](75000545/README.md) | Maston House | Seaford | `5b6a46dc-c3fb-45e9-8e56-0099ae8ee70c` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.0/3.5 = 3.60'}] |
| [76000582](76000582/README.md) | Indian River Life Saving Service Station | Bethany Beach | `6bfa792c-b16a-40d1-871f-c1eebd20d975` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [76000585](76000585/README.md) | Hall, Col. David, House | Lewes | `83a403ee-e3fe-4b93-bde8-2a844a5b2442` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [77000392](77000392/README.md) | Coleman House | Lewes | `294ec31d-73cb-4e6a-8670-67611e0359c7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.40'}] |
| [77000394](77000394/README.md) | Lewes Presbyterian Church | Lewes | `4b89de75-7377-4876-bcd7-4177474dcb80` | held | HELD | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/2.5 = 3.5'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/4.0/4.0/2.5 = 3.70'}] |
| [77000397](77000397/README.md) | Marsh, Peter, House | Rehoboth Beach | `727dfdf5-55c5-4300-9367-fa9d6196f43d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/2.5/3.5/3.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [77000399](77000399/README.md) | Ross, Gov. William H., House | Seaford | `1708a8a6-bdb6-44a6-88a9-c70ef7129bc0` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.0/2.0 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.2'}] |
| [77000400](77000400/README.md) | St. Luke's Protestant Episcopal Church | Seaford | `00ba341d-f35d-4d00-9899-b92d82538458` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.6'}] |
| [78000914](78000914/README.md) | Melson House | Atlanta | `3d4559d9-c60f-4836-979b-00511ab4d27b` | held | PASS | [{'label': 'Final', 'scores': '4/3.5/3/3.5/3.5 = 3.5'}] |
| [78000923](78000923/README.md) | Warren's Mill | Millsboro | `4d3a001d-ae5c-44ca-8dfa-426fe004c606` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3.5/2.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.2'}] |
| [78000927](78000927/README.md) | Burton Hardware Store | Seaford | `11bc6d73-c7e6-4f39-8e71-8665144bf81c` | finished | PASS | [{'label': 'Final', 'scores': '3/2.5/3/3.5/2.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |

## Census refs without a sculpt script yet

- 01000886 Ross Point School — status unmatched, held: no defensible footprint: nearest candidate 270.6m score 0.0
- 04001076 Fort Miles Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000246 West Woods Methodist Episcopal Church — status unmatched, held: no defensible footprint: nearest candidate 296.1m score 0.0
- 09000052 Woman's Christian Temperance Union Fountain — status unmatched, held: object: tier S, never forced into a building footprint
- 11000859 McColley's Chapel — status unmatched, held: no defensible footprint: nearest candidate 207.1m score 0.0
- 11000878 Robbins, David, Homestead — status unmatched, held: site: tier S, never forced into a building footprint
- 12000379 Tunnell--West House — status unmatched, held: no defensible footprint: nearest candidate 211.7m score 25.0
- 14000532 Adams Home Farm — status unmatched, held: no defensible footprint: nearest candidate 331.1m score 30.0
- 14000617 Union Wesley Methodist Episcopal Church Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000844 Evans-West House — status unmatched, held: no defensible footprint: nearest candidate 11.2m score 28.8
- 70000175 Maull House — status unmatched, held: no defensible footprint: nearest candidate 16.6m score 23.4
- 72000298 Fisher's Paradise — status unmatched, held: no defensible footprint: nearest candidate 17.5m score 22.5
- 73000553 Highball Signal — status unmatched, held: object: tier S, never forced into a building footprint
- 73000554 Sussex County Courthouse and the Circle — status unmatched, held: no defensible footprint: nearest candidate 173.5m score 19.0
- 73000555 Pagan Creek Dike — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000556 St. George's Chapel — status unmatched, held: no defensible footprint: nearest candidate 285.4m score 0.0
- 73000557 Carey's Camp Meeting Ground — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000560 Ponder, Gov. James, House — status unmatched, held: no defensible footprint: nearest candidate 12.8m score 27.2
- 73000561 Cannon's Ferry — status unmatched, held: site: tier S, never forced into a building footprint
- 74000606 Sudler House — status unmatched, held: no defensible footprint: nearest candidate 22.2m score 17.8
- 74000607 First Broiler House — status unmatched, held: no defensible footprint: nearest candidate 20.3m score 19.7
- 75000544 Bethel Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000583 Blackwater Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 28.1m score 11.9
- 76000584 Spring Banke — status unmatched, held: no defensible footprint: nearest candidate 20.5m score 19.5
- 76000586 Delaware Breakwater and Lewes Harbor — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000393 Lewes Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000395 Russell, William, House — status unmatched, held: no defensible footprint: nearest candidate 10.0m score 30.0
- 78000916 Trinity Methodist Episcopal Church — status unmatched, held: no defensible footprint: nearest candidate 16.6m score 23.4
- 78000918 Chipman's Mill — status unmatched, held: no defensible footprint: nearest candidate 289.2m score 0.0
- 78000928 Hearn and Rawlins Mill — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 78000929 Lawrence — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 78000930 Seaford Station Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003453 Maull, Thomas, House (Boundary Increase) — status unmatched, held: site: tier S, never forced into a building footprint
- 79000642 Fenwick Island Lighthouse Station — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79000643 Chandler, Capt. Ebe, House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79000644 Brick Hotel — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79000645 Gyles, Stella Pepper, House — status unmatched, held: no defensible footprint: nearest candidate 6.7m score 33.3
- 79000646 Judge's House and Law Office — status unmatched, held: no defensible footprint: nearest candidate 28.9m score 11.1
- 79000647 Pepper, Carlton, David, Farm — status unmatched, held: no defensible footprint: nearest candidate 36.9m score 3.1
- 79000648 Richards Mansion — status unmatched, held: no defensible footprint: nearest candidate 16.0m score 24.0
- 79000649 St. Paul's Episcopal Church — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79000650 Wright, Gardiner, Mansion — status unmatched, held: no defensible footprint: nearest candidate 32.4m score 7.6
- 79003307 Indian Mission Church — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79003308 Harmony Church — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79003309 Davis, Robert, Farmhouse — status unmatched, held: no defensible footprint: nearest candidate 289.7m score 0.0
- 79003311 Hitchens, Ames, Chicken Farm — status unmatched, held: no defensible footprint: nearest candidate 200.1m score 0.0
- 79003312 Indian Mission School — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79003313 Johnson School — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79003314 Harmon School — status unmatched, held: no defensible footprint: nearest candidate 6.2m score 33.8
- 79003315 Harmon, Isaac, Farmhouse — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 79003788 Abbott's Mill (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 80.2m score 30.0
- 80000940 Redden Forest Lodge, Forester's House, and Stable — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 80000941 Fisher Homestead — status unmatched, held: no defensible footprint: nearest candidate 21.1m score 18.9
- 82001030 Norwood House — status unmatched, held: no defensible footprint: nearest candidate 27.7m score 12.3
- 82002360 Ricards House-Linden Hall — status unmatched, held: no defensible footprint: nearest candidate 121.5m score 0.0
- 82002361 Short Homestead — status unmatched, held: no defensible footprint: nearest candidate 259.3m score 0.0
- 82002362 Spring Garden — status unmatched, held: no defensible footprint: nearest candidate 281.0m score 0.0
- 82002363 Cool Spring Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 8.0m score 32.0
- 82002364 Carlisle House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 82002365 Draper House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 82002366 Milton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82002367 Dodd Homestead — status unmatched, held: no defensible footprint: nearest candidate 9.4m score 30.6
- 82002368 Robinson, Jesse, House — status unmatched, held: no defensible footprint: nearest candidate 280.6m score 25.0
- 83001355 Dawson, Dr., House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 83001356 Milford Railroad Station — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 83001358 South Milford Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001359 Egglinton Hall — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 83001409 Eratt House — status unmatched, held: no defensible footprint: nearest candidate 33.7m score 6.3
- 83001410 Grier House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 83001411 Milford Shipyard Area Historic District — status unmatched, held: no defensible footprint: nearest candidate 30.6m score 39.4
- 83001412 Scott's Store — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 83003522 Richards Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000856 Old Bridgeville Fire House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 85002006 Faucett, Peter S., House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 85002007 Sipple, Thomas, House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 85002008 Perry-Shockley House — status unmatched, held: no defensible footprint: nearest candidate 14.3m score 25.7
- 85002696 Georgetown Coal Gasification Plant — status unmatched, held: no defensible footprint: nearest candidate 13.5m score 26.5
- 86002919 Mispillion Lighthouse and Beacon Tower — status unmatched, held: no defensible footprint: nearest candidate 34.6m score 5.4
- 86002972 First National Bank of Seaford — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 86002977 Sussex National Bank of Seaford — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 86002981 Building at 200--202A High Street — status unmatched, held: no defensible footprint: nearest candidate 10.7m score 29.3
- 86002982 Cox, J. W., Dry Goods Store — status unmatched, held: no defensible footprint: nearest candidate 17.3m score 22.7
- 86002983 Building at 218 High Street — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 86002985 Building at High and Cannon Streets — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 87001499 Messick, Dr. John W., House and Office — status unmatched, held: no defensible footprint: nearest candidate 294.3m score 0.0
- 87001514 Portsville Lighthouse — status unmatched, held: no defensible footprint: nearest candidate 231.3m score 0.0
- 88001056 Laurel Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000006 Lightship WLV 539 — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000289 National Harbor of Refuge and Delaware Breakwater Harbor Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001065 Bridgeville Public Library — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 90001071 St. John's Methodist Church — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 90001691 Chipman Potato House — status unmatched, held: no defensible footprint: nearest candidate 274.6m score 0.0
- 90001692 Collins Potato House — status unmatched, held: no defensible footprint: nearest candidate 29.6m score 10.4
- 90001693 Dickerson Potato House — status unmatched, held: no defensible footprint: nearest candidate 36.3m score 28.7
- 90001694 Hearn Potato House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 90001695 Hitch, E. L., Potato House — status unmatched, held: no defensible footprint: nearest candidate 15.1m score 24.9
- 90001696 Moore Potato House — status unmatched, held: no defensible footprint: nearest candidate 17.6m score 22.4
- 90001697 Phillips Potato House — status unmatched, held: no defensible footprint: nearest candidate 7.5m score 32.5
- 90001698 Ralph Potato House — status unmatched, held: no defensible footprint: nearest candidate 15.0m score 25.0
- 90001699 Rider Potato House — status unmatched, held: no defensible footprint: nearest candidate 274.6m score 0.0
- 90001700 Stanley Potato House — status unmatched, held: no defensible footprint: nearest candidate 287.6m score 0.0
- 90001701 West Potato House — status unmatched, held: no defensible footprint: nearest candidate 21.2m score 18.8
- 90001702 Wright Potato House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 91000910 All Saints' Episcopal Church — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 91000911 Teddy's Tavern — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 91000912 Hopkins' Covered Bridge Farm — status unmatched, held: no defensible footprint: nearest candidate 18.1m score 21.9
- 91000913 Ellendale State Forest Picnic Facility — status unmatched, held: no candidate footprint within 300m of NRHP point
- 92000462 Lewes Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000361 Bridgeville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001118 Ross, Edgar and Rachel, House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
- 98001092 Adams, Joseph T., House — status queued, held: matched (score>=34), sculpt queued in index order; state wave in progress
