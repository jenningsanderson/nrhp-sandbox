# Iron County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-iron-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 15, "finished": 0, "held": 11, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000355](00000355/README.md) | Lyman, William and Julia, House | Parowan | `c30d43ff-914f-4ae6-8821-5dc47df9308c` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [75001807](75001807/README.md) | Smith, Jesse N., House | Parowan | `87b40d7d-db7e-4868-a7ed-2be3ca2b2645` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [76001818](76001818/README.md) | Parowan Meetinghouse | Parowan | `4e2405dc-7cc0-4ee0-a0e2-ae5a096dc430` | held | HELD | [{'label': 'Final', 'scores': '3/1/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [78002662](78002662/README.md) | Wood, George H., House | Cedar City | `94635740-c86a-4435-b257-150ec53d5da5` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83004400](83004400/README.md) | Ensign-Smith House | Paragonah | `aaa5dae2-2fc0-4e20-b9f0-001c4f899616` | held | HELD | [{'label': 'Final', 'scores': '3/1/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [84002184](84002184/README.md) | Cedar City Railroad Depot | Cedar City | `c1c9db35-45d3-4132-9a65-bf17f8de45b7` | held | HELD | [{'label': 'Final', 'scores': '2/1/1/3/2 = 1.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [84002186](84002186/README.md) | Old Main and Science Buildings | Cedar City | `43ee6334-cbe6-415a-9338-dcc794d107ad` | held | HELD | [{'label': 'Final', 'scores': '3/3/1/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85000806](85000806/README.md) | Modena Elementary School | Modena | `725760ac-d84c-49c8-bb93-40c7ebfdf569` | held | HELD | [{'label': 'Final', 'scores': '2/1/1/3/3 = 2.00'}, {'label': 'Re-Judge', 'scores': '2/3/3/3/3 = 2.80'}] |
| [85000961](85000961/README.md) | Page, Daniel R. and Sophia G., House | Page Ranch | `7c6de67d-2ec2-46fc-a8e4-4d8bd2b4859e` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}] |
| [89001993](89001993/README.md) | US Post Office--Cedar City Main | Cedar City | `452b962a-fe1c-459f-8532-2ec15f5db1cc` | held | HELD | [{'label': 'Final', 'scores': '3/1/1/3/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/2 = 2.60'}] |
| [94000295](94000295/README.md) | Meeks--Green Farmstead | Parowan | `0cb52368-4d3f-4459-adc9-20481589b4ef` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |

## Census refs without a sculpt script yet

- 04000677 Cedar City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000843 Old Irontown — status unmatched, held: site: tier S, never forced into a building footprint
- 83004385 Caretaker's Cabin — status unmatched, held: Extant historic cabin at NRHP point but no Overture footprint there; nearest candidate 229.2 m away in newer visitor-center cluster. No defensible footprint.
- 83004386 Visitor Center — status unmatched, held: Extant 1937 log visitor center near Point Supreme but zero Overture candidates. No defensible footprint.
