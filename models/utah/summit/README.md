# Summit County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-summit-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 111 · sculpt scripts: 98 · packages built: 98 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 111, "finished": 19, "held": 79, "queued": 0, "unmatched": 13, "publishableRefs": 19}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000958](01000958/README.md) | Beech, Thomas and Jane, House | Coalville | `af191a6f-4224-49e9-adbc-3423077792c0` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |
| [02000504](02000504/README.md) | Watson, Patrick B., House | Park City | `477d4797-c240-4265-ae19-05497adf4c36` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/3.5 = 3.30'}] |
| [03000155](03000155/README.md) | McPolin Farmstead | Park City | `d16f7b10-c0cf-443c-aaa6-d9106628216f` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [05000187](05000187/README.md) | Maycock, John, Cabin | Kamas | `a8064edd-dbf1-412e-81f8-7c26acb2a146` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2.5 = 3.10'}] |
| [09000019](09000019/README.md) | Boyden Block | Coalville | `5676e0f9-c8ab-4304-a06c-d16b1b5d24e6` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [09000639](09000639/README.md) | O'Mahony Dining Car No. 1107 | Oakley | `71891f76-f774-44da-8697-618eaa1d7f13` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/4/3.5/4/3.5 = 3.70'}] |
| [15000959](15000959/README.md) | Park City High School | Park City | `c3032b6b-406d-4b7c-b7df-0dab8123956c` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/3 = 3.30'}] |
| [78002694](78002694/README.md) | Summit County Courthouse | Coalville | `3d8a9714-f1d2-4550-a8a8-5996ab04a38b` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/3 = 3.20'}] |
| [78002696](78002696/README.md) | LDS Park City Meetinghouse | Park City | `f20a865e-4c77-4648-8688-fbb28979f980` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/3.5 = 3.40'}] |
| [78002697](78002697/README.md) | Park City Miner's Hospital | Park City | `ea5e0229-d9eb-476c-ab45-e2fc835404fe` | finished | PASS | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/3.5 = 3.70'}] |
| [78002699](78002699/README.md) | Washington School | Park City | `db41b7dd-6a71-4acf-b83b-a009a81ed3fc` | finished | PASS | 3.5 |
| [79002512](79002512/README.md) | St. Mary Of The Assumption Church and School | Park City | `af047419-5324-4a16-a4ec-f898a72918a1` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [80003970](80003970/README.md) | Park City Community Church | Park City | `f0463545-2937-49e4-9862-9bfe2f5a8617` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [80003971](80003971/README.md) | St. Luke's Episcopal Church | Park City | `fee30d3f-2fb7-4302-b5f6-190fc5328ecd` | finished | PASS | 3.7 |
| [82004161](82004161/README.md) | Allen, Thomas L., House | Coalville | `fb5b6bc9-a123-420b-8e96-9b673a9c4d84` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}] |
| [82004162](82004162/README.md) | Boyden, John, House | Coalville | `7826c432-6c98-44c7-b32f-5763d71969bd` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [82004163](82004163/README.md) | Hoyt, Samuel P., House | Hoytsville | `330b804b-6a4d-4f9e-8c3d-201af10456de` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [82004164](82004164/README.md) | Myrick, William and Martha, House | Kamas | `5b754fe9-ccf6-40b4-9cf6-a65975a33121` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [83003192](83003192/README.md) | Lyons, Oscar F., House | Peoa | `60150a30-71e3-4428-b4af-0e1b3171328d` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3/3/3.5 = 3.30'}] |
| [84000154](84000154/README.md) | Bogan Boarding House | Park City | `fdfa73fc-8d4a-402c-81f5-faafe6292456` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/4 = 3.40'}] |
| [84000155](84000155/README.md) | Diem, John, House | Park City | `1bce12bb-d6c0-4784-9846-55d5a3875a5e` | finished | PASS | 3.6 |
| [84000156](84000156/README.md) | House at 101 Prospect Street | Park City | `c6daf4c8-69bf-45f3-9f8e-bdbf1c80e98f` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3.5/3/2.5 = 3.10'}] |
| [84000158](84000158/README.md) | Rowe, Nicholas, House | Park City | `5cdd757d-3d16-40c3-9370-3f53a24fc8dd` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [84000160](84000160/README.md) | Whitehead, Charles C., House | Park City | `763c62d2-16bb-4628-ba31-8bfc870b7491` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}] |
| [84000163](84000163/README.md) | Birch, Annie, House | Hoytsville | `d96f6e8d-829e-4bf6-b892-402124a56e77` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [84002226](84002226/README.md) | Austin, William, House | Park City | `8a164081-e1e6-43ed-9120-6bfebb805c5e` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3.5/3/4 = 3.40'}] |
| [84002230](84002230/README.md) | Barnes, Charles, House | Park City | `6d948c68-67e3-49fc-a723-d3d60c974bb6` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2.5 = 3.10'}] |
| [84002238](84002238/README.md) | Barrett, Richard, House | Park City | `136ad3d6-05e1-48de-88f0-b4c7be863e0a` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/2.5 = 3.20'}] |
| [84002239](84002239/README.md) | Barry, George J., House | Park City | `fcc27765-04e7-4c72-8382-00a1c4ebfb1e` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}] |
| [84002240](84002240/README.md) | Beggs, Ellsworth J., House | Park City | `442fca93-be22-475d-9242-5b16972d12fd` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [84002241](84002241/README.md) | Brown, Otis L., House | Park City | `ac29802e-0eda-432b-9006-541a8b4975c5` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002242](84002242/README.md) | Buck, John W., House | Park City | `2faaa21d-1a9e-4371-a59f-9279b2ce82eb` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/4/3.5/3.5/2.5 = 3.50'}] |
| [84002243](84002243/README.md) | Campbell, William, House | Park City | `74e39592-af59-4970-bd60-4f9a09cc088e` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [84002244](84002244/README.md) | Carling, Benedictus, House | Park City | `1ba1d115-02b7-4e3e-bdb3-fc24ffeee810` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [84002245](84002245/README.md) | Cassidy, James, House | Park City | `ec527910-acac-4b45-844c-ffed603d54e8` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [84002246](84002246/README.md) | Cavanaugh, James House | Park City | `2044a66b-9c50-4030-b74f-c85385a3334b` | held | PASS | — |
| [84002247](84002247/README.md) | Clark, Peter, House | Park City | `3811e2c0-f586-4e7b-9d90-db2f671def7b` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [84002248](84002248/README.md) | Condon, David F. and Elizabeth, House | Park City | `ac91927e-b44c-480c-87db-6705f776a59f` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/4/3.5/3/2.5 = 3.30'}] |
| [84002249](84002249/README.md) | Cunningham, John F., House | Park City | `38d27467-a677-4023-ad1a-acd616618449` | held | PASS | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 4/3.5/3.5/3.5/3.5 = 3.60'}] |
| [84002262](84002262/README.md) | Durkin, Joseph, House | Park City | `964baff8-85c4-4f84-bc9e-1d8313f4c792` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 4/3.5/4/3.5/2.5 = 3.50'}] |
| [84002267](84002267/README.md) | Farthelos, Peter, House | Park City | `9d409876-d51e-48fe-b2d5-7169a632641d` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3/3.5/3/3 = 3.20'}] |
| [84002270](84002270/README.md) | Frkovich, Mike, House | Park City | `79ed7e68-a828-4568-9f16-f5adde7a3ac8` | held | PASS | — |
| [84002272](84002272/README.md) | Gray, Levins D., House | Park City | `d9f7e7d3-d320-478c-be12-be58941a59f5` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [84002274](84002274/README.md) | Hansen, Frank, House | Park City | `5e854c32-e649-44ae-b554-1415df20911b` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/4/3/2 = 3.20'}] |
| [84002277](84002277/README.md) | Harris, Joseph D., House | Park City | `fd7e2960-8d80-43af-b561-0f886fb6f319` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [84002279](84002279/README.md) | Harris, William H., House | Park City | `32d73fd2-9a21-415f-9e70-ca30f2d094ad` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002281](84002281/README.md) | Haumann, Harry W., House | Park City | `ab956e05-9a90-4319-94f4-368310d103a6` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [84002283](84002283/README.md) | Hinsdill, Henry M., House | Park City | `518780e2-4e37-43ff-abbc-4c272f915fb9` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [84002290](84002290/README.md) | Holman, Samuel, House | Park City | `50ecb985-b7e6-4edd-b336-7be9e8f1d296` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002297](84002297/README.md) | House at 343 Park Avenue | Park City | `3f368013-9ab6-4f7a-b55a-59a9320ecf46` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002299](84002299/README.md) | House at 555 Deer Valley Road | Park City | `e5e6dda4-04b4-4feb-a747-509d6f2144cf` | held | PASS | — |
| [84002301](84002301/README.md) | House at 577 Deer Valley Road | Park City | `f8d3775d-2a0b-4764-a9cc-2834a8f781ac` | held | PASS | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 4/3.5/3.5/3.5/3.5 = 3.60'}] |
| [84002304](84002304/README.md) | House at 62 Daly Avenue | Park City | `d72f8291-db27-4329-abfe-41e33a5a3ed4` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002308](84002308/README.md) | House at 622 Rossie Hill Drive | Park City | `4891fb85-7bf5-4ab4-8e7e-ee16a138d6b7` | held | PASS | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/4/3.5/3.5 = 3.60'}] |
| [84002311](84002311/README.md) | IOOF Relief Home | Park City | `1fd68992-7f52-49c4-a264-c7494ae249dc` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002315](84002315/README.md) | Jenkins, Joseph J., House | Park City | `8bbd26c2-fadd-45e3-977b-9e934e9a0cc1` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [84002318](84002318/README.md) | Johnson, Carl G., House | Park City | `d2bce023-6bcf-4e08-ac6e-421cf0018c0c` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 4/3.5/4/3.5/2.5 = 3.50'}] |
| [84002322](84002322/README.md) | Jones, Elizabeth M., House | Park City | `0b228961-7a00-4a44-8bee-e0ac65b0d2f7` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [84002325](84002325/README.md) | Kimball, Burt, House | Park City | `e3a1c85a-2d89-464e-9785-4b6592936712` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002329](84002329/README.md) | Kimball, Ernest Lynn, House | Park City | `cb24172f-7929-4a2e-b1ff-a9683d799dfa` | held | PASS | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 4/3.5/4/3/4 = 3.70'}] |
| [84002331](84002331/README.md) | Lindorff, Alfred, House | Park City | `43e05429-07b2-4c37-983a-2268ee06fc0b` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002333](84002333/README.md) | Meadowcroft, Charles, House | Park City | `6d6c37a3-64e5-4971-a44e-4c055256c113` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002338](84002338/README.md) | Morgan, Jesse, House | Park City | `4bde5d69-e123-464d-8077-a5a334ad4594` | held | PASS | — |
| [84002340](84002340/README.md) | Murdock, Jack M., House | Park City | `1977b13d-1f69-4f17-a881-2824015e57dd` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [84002343](84002343/README.md) | Murray, George, House | Park City | `bafc1cbd-7a39-410b-a106-2f4636b19458` | held | HELD | [{'label': 'Re-Judge', 'scores': 'M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002345](84002345/README.md) | Raddon, LaPage H., House | Park City | `87cba1fd-5e04-41e6-8a58-f906e97fc8f6` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [84002349](84002349/README.md) | Raddon, Samuel L., House | Park City | `aa59d69f-1eb1-4791-82de-ca2e28507b1f` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [84002354](84002354/README.md) | Richardson, Jacob F., House | Park City | `ba84e645-bdb4-477e-bb87-de4265ced753` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [84002356](84002356/README.md) | Snyder, Wilson I., House | Park City | `e1e27889-457f-444c-b66d-819dbfebea06` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002357](84002357/README.md) | Streeter, Eugene, House | Park City | `2557e938-797c-4e44-a099-40efeaa28ee0` | finished | PASS | 3.6 |
| [84002360](84002360/README.md) | Sullivan, James R. and Mary E., House | Park City | `7290e64b-868b-4c76-b1e8-cb7f6d412e07` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002362](84002362/README.md) | Sutton, Ephraim D. and William D., House | Park City | `b5502cbb-a613-4909-a791-dad46b6dbd5f` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002363](84002363/README.md) | Thomas, Milton and Minerva, House | Park City | `78b2e77c-c4bb-4418-8c42-537a0248ce64` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/4/4/2.5 = 3.60'}] |
| [84002364](84002364/README.md) | Tretheway, William, House | Park City | `8f66e0c5-271e-4fb7-ac49-ac5ea2d7c7f6` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002366](84002366/README.md) | Urie, Matthew, House | Park City | `c88552df-ea9a-4bbb-8b8f-d86c1be85dcf` | finished | PASS | 3.7 |
| [84002368](84002368/README.md) | Walker, Samuel D., House | Park City | `6441b023-9ff9-4fdc-aafe-d7ca1887607a` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [84002370](84002370/README.md) | Watson, Irinda, House | Park City | `29c5e193-f7a7-498f-92b5-7b2d3d324897` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [84002372](84002372/README.md) | Welch-Sherman House | Park City | `3cc8787a-d3aa-4060-be15-1fe383a15930` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002375](84002375/README.md) | Wells, Hannah, House | Park City | `9f0f0214-56b0-4a02-b4c7-5bb7c9825a56` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002378](84002378/README.md) | Wilcocks, Walter and Ann, House | Park City | `6ba93dae-9e74-4ddb-b434-674c3b792430` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3/4/2 = 3.20'}] |
| [84002418](84002418/README.md) | Wilkinson-Hawkinson House | Park City | `f2462642-f0a9-42fc-9c25-e44d7644a64c` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [84002419](84002419/README.md) | Williams, Nathaniel J., House | Park City | `0994de85-e85a-46d1-b897-6a28e45b1998` | finished | PASS | 3.5 |
| [84002420](84002420/README.md) | Williams, Reese, House | Park City | `50db2e61-6b22-48fc-a7a0-973a235d4395` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/3.5/4/2.5 = 3.50'}] |
| [84002421](84002421/README.md) | Willis, Joseph S., House | Park City | `eb1a8048-164c-402e-ac8f-a776bf4bc3e4` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [84002422](84002422/README.md) | Wilson-Shields House | Park City | `6e01e046-7ae3-4c35-b0cb-7f5eea9ed8a5` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [84003997](84003997/README.md) | Shields, John, House (Additional Documentation) | Park City | `a58620eb-f3f9-4d33-93cb-4bfbca2fafd9` | finished | PASS | 3.5 |
| [84004002](84004002/README.md) | Weeter, John C., House | Park City | `60c15018-d4dc-46d7-b4f5-2ca89f4c3692` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [85000815](85000815/README.md) | Marsac Elementary School | Park City | `7822cfae-0ac4-42f3-a87d-164fbf0b64d9` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [85001133](85001133/README.md) | Hewlett, Verner O., Ranch House | Woodland | `06a5022c-242e-400b-b690-515ca00f5852` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2 = 3.10'}] |
| [86000162](86000162/README.md) | Doyle, John, House | Park City | `9f538bd4-e328-4ec4-8a8c-713b0da79735` | finished | PASS | 3.8 |
| [88000386](88000386/README.md) | Rogers, John H. and Margaretta, House | Park City | `4e5bd88f-e543-4dc7-a2ee-0e18803ff7f8` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3.5/3/4 = 3.40'}] |
| [88003000](88003000/README.md) | Echo Church and School | Echo | `8dc4cca1-285d-4a46-9049-852f8c6e6920` | finished | PASS | 4.0 |
| [94000531](94000531/README.md) | Bardsley, Dr. William, House | Park City | `c35dbfb0-123f-43cc-9659-afeac53573f4` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [96001324](96001324/README.md) | Park City High School Mechanical Arts Building | Park City | `689290c2-f7f3-42d3-b928-af0498f3862a` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/4/3.5/3.5/2.5 = 3.50'}] |
| [97000226](97000226/README.md) | Grix, John, Cabin | Kamas | `48c8dfbf-18eb-4e65-b9a7-2a786fd9db24` | finished | PASS | 3.5 |
| [97000805](97000805/README.md) | Echo School | Echo | `69bbe5a9-e83b-4e95-acdc-a2c3f73aa4d8` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [99000217](99000217/README.md) | St. John's Swedish Lutheran Church | Park City | `7e343767-bf6b-4a51-9f04-167bb700e848` | finished | PASS | 3.9 |
| [99000620](99000620/README.md) | House at 463 Park Ave. | Park City | `571d0c10-253a-47eb-b143-c3cadf3628d6` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 03000159 Echo Post Office — status unmatched, held: Extant tiny post office (moved ~50 ft north in 2003, still operating at 3455 S Echo Rd) but no defensible footprint: nearest candidate is 34.3 m away and 272.2 m2 (school/church scale, rejected by size); all candidates >=34 m and none small. No footprint in the local Overture dump near the point either.
- 100009571 Little Bell Mine Site — status unmatched, held: site: tier S, never forced into a building footprint
- 100011167 Silver King Coalition Mine Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000855 Kimball Stage Stop — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78002695 Howe Flume Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79002511 Park City Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002250 Cunningham, Thomas, House — status unmatched, held: Demolished: nomination Text PDF contains a Request for Removal listing Thomas Cunningham House, 139 Main St, reason 'Demolished' (with 2016 aerial); Photos PDF in cache is a corrupt 1.9 KB placeholder. Candidate traces at the point are replacement/other buildings, not the c.1885 hall-and-parlor house. No extant footprint to model.
- 84002253 Durkin Boarding House — status unmatched, held: No defensible footprint: documented large two-story T-plan boarding house with two-story porch, but nearest candidate is 73.3 m2 / 3.58 m tall (one-story scale, rejected by size/height), next named candidate is 'The Centennial' (173.3 m2, rejected by name), and candidate 3 is Bogan Boarding House claimed in SU-1. Remaining traces are house-scale and >24 m. Building apparently replaced; do not force.
- 84002294 House at 1101 Norfolk Avenue — status unmatched, held: No defensible footprint: nearest Overture candidate is 170.7 m from the NRHP point (all candidates >=170 m, score 0), so the point is erroneous or the 20-ft-square 1.5-story house footprint is absent from Overture 2026-12-16.0. No candidate within 25 m and no name/address convergence; do not force.
- 84002336 Mitchell, Byron T., House — status unmatched, held: No defensible footprint: nearest candidate 27.2 m (score 12.8, 173.5 m2) exceeds the 25 m limit and is oversize for the 1.5-story brick L-plan cross-wing house; other traces 36-87 m are consistent with the nomination's non-contributing outbuildings (barn/granary/garage). No size/address convergence within limit; do not force.
- 86001251 Ecker Hill Ski Jump — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000413 Union Pacific Park City Branch Railroad Grade — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000436 Glenwood Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
