# Wayne County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-wayne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 18, "finished": 4, "held": 6, "queued": 0, "unmatched": 8, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72000098](72000098/README.md) | Fruita Schoolhouse | Fruita | `10aba0b7-9c85-46a8-990d-d8a12396cfcf` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [75001835](75001835/README.md) | Nielson, Hans Peter, Gristmill | Bicknell | `2f2d5cf1-12da-45e6-8707-4597062ccd15` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85000687](85000687/README.md) | Loa Tithing Office | Loa | `1a48605c-23ac-423b-890a-f1165ee7c6ae` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [85000688](85000688/README.md) | Teasdale Tithing Granary | Teasdale | `2ab89775-fdc3-4317-b4db-f2eed2b30507` | finished | PASS | [{'label': 'Final', 'scores': '4/3/2/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/4 = 3.60'}] |
| [86000753](86000753/README.md) | Grover School | Grover | `fb9b8c4d-f46c-497a-8dc8-a378f529f2ca` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '2/3/3/3/2 = 2.60'}] |
| [90001825](90001825/README.md) | Hanksville Meetinghouse--School | Hanksville | `1ae3f8b1-4a7e-46ea-bf61-b5965980f086` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [93000411](93000411/README.md) | Torrey Log Church--Schoolhouse | Torrey | `95b1bcc2-d7bb-4bf8-ad0d-9583896fb825` | finished | PASS | [{'label': 'Final', 'scores': '4/4/2/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/4 = 3.60'}] |
| [96001325](96001325/README.md) | Lee, Charles W. and Leah, House | Torrey | `fb37eb02-7efa-45aa-95e0-1910b1300bde` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/2 = 2.60'}] |
| [99001094](99001094/README.md) | Behunin, Elijah Cutler, Cabin | Torrey | `0a5ea25d-4bd2-4f5e-900e-7772c2ced6a4` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/2/4 = 3.00'}] |
| [99001096](99001096/README.md) | Morrell, Lesley, Line Cabin and Corral | Torrey | `2c0b97b0-4196-40e7-8e60-5b6f571e28d2` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/3 = 3.20'}] |

## Census refs without a sculpt script yet

- 85000821 Wayne County High School — status unmatched, held: Wayne County High School (1934/37, 55 N Center Bicknell) demolished (architect listing notes demolished; Text/Photos PDFs not digitized); top e512ada9 3137m2 point-in is modern school complex, not historic building. No model.
- 88001251 D.C.C. & P. Inscription "B" — status unmatched, held: site: tier S, never forced into a building footprint
- 97000246 Fruita Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001090 Civilian Conservation Corps Powder Magazine — status unmatched, held: structure: tier S, never forced into a building footprint
- 99001092 Oyler Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 99001093 Cathedral Valley Corral — status unmatched, held: structure: tier S, never forced into a building footprint
- 99001095 Hanks' Dugouts — status unmatched, held: site: tier S, never forced into a building footprint
- 99001097 Pioneer Register — status unmatched, held: site: tier S, never forced into a building footprint
