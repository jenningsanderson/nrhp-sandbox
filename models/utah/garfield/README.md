# Garfield County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-garfield-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 26, "finished": 2, "held": 9, "queued": 0, "unmatched": 15, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78002660](78002660/README.md) | Bryce Canyon Airport | Panguitch | `97bdf819-87f2-4bd3-9470-115d9cfaaa6d` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2.5/1.5 = 2.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2 = 3.00'}] |
| [84000148](84000148/README.md) | Panguitch Carnegie Library | Panguitch | `92e6638a-0fd3-4287-a179-a348d664a765` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/2/3.5/4.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/4.5 = 3.70'}] |
| [85000805](85000805/README.md) | Boulder Elementary School | Boulder | `f51c4b68-8fb0-4e1f-b7e6-11793db84b41` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2.5/3.5/2 = 2.50'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [95000424](95000424/README.md) | National Park Service Housing, Old, Historic District | Bryce Canyon | `9438e25b-1e70-4c77-bb32-a041449be298` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.5/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [95000426](95000426/README.md) | Utah Parks Company Service Station | Bryce Canyon | `b60c90cf-0ba5-4adf-907f-980cecf69014` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/2.5/4 = 2.90'}, {'label': 'Re-Judge', 'scores': '2.5/2/2.5/3/4 = 2.80'}] |
| [95000427](95000427/README.md) | Rainbow Point Comfort Station and Overlook Shelter | Bryce Canyon | `9ddcdd36-bf4a-4e66-bbe8-4395bad58225` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [95000428](95000428/README.md) | Loop C Comfort Station | Bryce Canyon | `2400ccec-51af-4322-bd52-5464a7991763` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/2.5/2.5/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3/2 = 2.70'}] |
| [95000429](95000429/README.md) | Loop D Comfort Station | Bryce Canyon | `9b0f2781-11ba-4119-bfbc-fccb84b52ed7` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/2.5/2.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/2.5 = 2.80'}] |
| [95000430](95000430/README.md) | Administration Building, Old | Bryce Canyon | `b0cce053-3718-4bcf-88b5-10997851353a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3.5/3/4.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4.5 = 3.60'}] |
| [98001376](98001376/README.md) | Panguith Social Hall | Panguitch | `05d03d75-1b47-4995-a557-332df28a189a` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '2.5/3.5/3/3/2 = 2.80'}] |
| [99000399](99000399/README.md) | Owens Jr., William T. and Mary Isabell R., House | Panguitch | `45852f33-3598-4329-99fc-c7d8df099062` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2.5/3.5/2 = 2.50'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |

## Census refs without a sculpt script yet

- 06000230 Henderson, William Jasper, Jr., and Elizabeth, House — status unmatched, held: Henderson House (1917, 3,000 sq ft Arts & Crafts bungalow, Cannonville): nearest candidate 280.9 m away, all candidates score 0 with no name/address convergence; no defensible footprint in Overture candidates.
- 06001068 Panguitch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000127 Escalante Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76001815 Coombs Village Site — status unmatched, held: site: tier S, never forced into a building footprint
- 76001816 Starr Ranch — status unmatched, held: site: tier S, never forced into a building footprint
- 82004792 Hole-in-the-Rock Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 87001339 Bryce Canyon Lodge and Deluxe Cabins — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001250 Kolb Brothers "Cat Camp" Inscription — status unmatched, held: site: tier S, never forced into a building footprint
- 95000422 Bryce Canyon National Park Scenic Trails Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000423 Under-the-Rim Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000425 Bryce Inn — status unmatched, held: Bryce Inn (large irregular one-story, Sunrise Point): nearest candidate 183.8 m is the 50 m2 Loop C comfort-station trace; no large irregular footprint near the point; no defensible footprint.
- 95000431 Riggs Spring Fire Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000433 Horse Barn — status unmatched, held: Horse Barn documented 18x21.5 ft (36 m2): only nearby traces are 230/289 m2 long corral/complex outlines at 2.6/4.5 m, neither a defensible barn footprint; no separate footprint.
- 95000434 Bryce Canyon Lodge Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001091 Oak Creek Dam — status unmatched, held: structure: tier S, never forced into a building footprint
