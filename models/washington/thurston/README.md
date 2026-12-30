# Thurston County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-thurston-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 68 · sculpt scripts: 34 · packages built: 34 · package failures: 0 · census refs without sculpt: 34
- Index counts: `{"entries": 68, "finished": 0, "held": 34, "queued": 0, "unmatched": 34, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000251](02000251/README.md) | Erickson, Jonas and Maria Lovisa, Farmstead | Rochester | `989a9b5e-1032-46a9-bbd7-ea008d76c61f` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}] |
| [07000134](07000134/README.md) | General Administration Building | Olympia | `88c3dfea-cd07-4ee2-ae92-03f1a5a39e41` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [07000135](07000135/README.md) | Georgia--Pacific Plywood Company Office | Olympia | `b7b1de95-925b-4198-ac13-1aac22efc32c` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06'}] |
| [100002706](100002706/README.md) | Capital Savings and Loan Association | Olympia | `dc21a50b-22db-45cc-b9f3-f5f2b3e629ef` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}] |
| [100010925](100010925/README.md) | Radio Station KGY | Olympia | `96ce3017-febb-4d2a-88bd-a611be4a225c` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92'}] |
| [100011856](100011856/README.md) | National Guard Armory - Olympia | Olympia | `1ba7fa17-5e07-4d5d-8a83-b12ade59a132` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92'}] |
| [15000500](15000500/README.md) | Schmidt, Trueman and Virginia, House | Olympia | `d0c30505-f426-40c7-afaa-26421ddd6b1d` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}] |
| [15000501](15000501/README.md) | Washington State Library | Olympia | `ea534170-3c1b-4250-9deb-24f3a85632b8` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}] |
| [15000910](15000910/README.md) | Stoecker, Richard & Lydia | Olympia | `32177acf-52d4-45e2-87ac-28d85f39443f` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3'}] |
| [74001982](74001982/README.md) | Tenino Depot | Tenino | `eac6b020-7bdd-4637-8e4b-c3f81890e339` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [75001877](75001877/README.md) | Old Capitol Building | Olympia | `d5b31086-080f-4f5b-a05a-67592e01262a` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}] |
| [78002779](78002779/README.md) | Cloverfields | Olympia | `f9010173-bba9-454d-93a7-3853814fe9f2` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [78002780](78002780/README.md) | McCleary, Henry, House | Olympia | `7acf0f03-f1d8-4d55-8d97-9ca9ca4f07aa` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}] |
| [79002562](79002562/README.md) | Bigelow, Daniel R., House | Olympia | `cb97a3f5-0c41-4df3-97de-fca39c4f1944` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.2, mean 3.14'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.2, mean 3.14'}] |
| [79002565](79002565/README.md) | Women's Club | Olympia | `a196fe96-3af1-47b9-b88f-2391f8684a90` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.2, mean 3.14'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.2, mean 3.14'}] |
| [81000592](81000592/README.md) | Thurston County Courthouse | Olympia | `4cc1c09c-af86-4657-8107-0243b12ca530` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1'}] |
| [82004299](82004299/README.md) | Olympia Public Library | Olympia | `e02d2c14-f70c-4b18-b89f-0a42d66ea024` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [84003632](84003632/README.md) | Hale, Calvin and Pamela, House | Olympia | `1de5742d-70a3-4c12-aeb4-71c591dcd14b` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [84003636](84003636/README.md) | Tumwater Methodist Church | Tumwater | `695adf3d-c3ac-4569-b1f2-efd8382d3ad0` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [85000351](85000351/README.md) | Meyer House | Olympia | `bbac7a19-f266-4d70-8b2a-f3b48a3db5d4` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [87000869](87000869/README.md) | Olympia National Bank | Olympia | `b9686dec-1bc6-4395-bd81-31618a8a406c` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02'}] |
| [87000870](87000870/README.md) | Jeffers Studio | Olympia | `0f6c9193-1981-4073-b71c-7f03f2f22f7a` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [87000871](87000871/README.md) | American Legion Hall | Olympia | `bf2c0fa4-6eaa-4efe-aeb0-dfdd3d9d875d` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [88000690](88000690/README.md) | Elks Building | Olympia | `10f066de-2ac3-4c95-bea9-31298b744376` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [88000693](88000693/README.md) | Colvin House | Tenino | `39a25d0a-b277-445c-9b9d-4b1a456ec3b4` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06'}] |
| [88000697](88000697/README.md) | Long Lake Recreation Hall | Lacey | `d9a43bec-8d48-413a-97a7-1467fb94d483` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [88000699](88000699/README.md) | Union Mills Superintendent's House | Olympia | `1447cdad-7feb-4ab8-9240-152f8449fa78` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02'}] |
| [88000700](88000700/README.md) | Rice, L. N., House | Yelm | `29fa44fe-1687-4513-b1cb-7c382a67eba5` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06'}] |
| [90000707](90000707/README.md) | Lackamas School | Yelm | `378cd079-2fde-4fe1-a18b-9537cd8c0b76` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [90000784](90000784/README.md) | Rochester Elementary School | Rochester | `c75e2bd3-45c4-4861-a97f-41a678014ee4` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92'}] |
| [90001075](90001075/README.md) | Delphi School | Olympia | `120e8a5f-3d38-4b53-b76c-a7d95a09ee64` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [90001094](90001094/README.md) | Gate School | Rochester | `a5d92591-3b76-4afa-a665-b97bbf8199f7` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [90001248](90001248/README.md) | Nisqually School | Olympia | `bdad14d5-a129-48f7-851f-d9308a83bedc` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4'}] |
| [92000783](92000783/README.md) | Steele, Alden Hatch, House | Olympia | `68ec43f9-b352-41cf-a03b-413f93585505` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.6, mean 2.82'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.6, mean 2.82'}] |

## Census refs without a sculpt script yet

- 02001616  — status unmatched, held: —
- 04000159  — status unmatched, held: —
- 04001008  — status unmatched, held: —
- 09000732  — status unmatched, held: —
- 100009615  — status unmatched, held: —
- 75001876  — status unmatched, held: —
- 78002781  — status unmatched, held: —
- 78002782  — status unmatched, held: —
- 79002563  — status unmatched, held: —
- 79002564  — status unmatched, held: —
- 81000591  — status unmatched, held: —
- 82004300  — status unmatched, held: —
- 83003354  — status unmatched, held: —
- 83003355  — status unmatched, held: —
- 87000691  — status unmatched, held: —
- 87000712  — status unmatched, held: —
- 87000713  — status unmatched, held: —
- 87000715  — status unmatched, held: —
- 87000868  — status unmatched, held: —
- 87000872  — status unmatched, held: —
- 88000694  — status unmatched, held: —
- 88000695  — status unmatched, held: —
- 88000696  — status unmatched, held: —
- 88000701  — status unmatched, held: —
- 88000702  — status unmatched, held: —
- 90000708  — status unmatched, held: —
- 90000709  — status unmatched, held: —
- 91001441  — status unmatched, held: —
- 91001516  — status unmatched, held: —
- 93001339  — status unmatched, held: —
- 95000801  — status unmatched, held: —
- 95000803  — status unmatched, held: —
- 97000323  — status unmatched, held: —
- 98001018  — status unmatched, held: —
