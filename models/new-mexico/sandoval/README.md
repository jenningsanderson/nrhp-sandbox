# Sandoval County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-sandoval-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 12, "finished": 0, "held": 4, "queued": 0, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000927](77000927/README.md) | Our Lady of Sorrows Church | Bernalillo | `2867319f-0486-4730-bc75-27a3fc8f1040` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/2.5/3 = 3.10'}] |
| [80002570](80002570/README.md) | San Ysidro Church | Corrales | `41301925-b785-4630-8bc3-03b0e37cc351` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/3 = 3.20'}] |
| [96000266](96000266/README.md) | Roosevelt School | Bernalillo | `6203d9f5-44c1-4884-9992-143b8c710474` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/3/2 = 2.30'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/2 = 2.70'}] |
| [97001592](97001592/README.md) | Santo Domingo Indian Trading Post | Domingo | `80672bc9-2812-4137-b1e5-b8aa992f8902` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/2.5/2.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2.5 = 3.10'}] |

## Census refs without a sculpt script yet

- 66000042 Bandelier National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001145 Pueblo of Santo Domingo (Kiua) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001146 Zia Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001147 Jemez State Monument — status unmatched, held: site: tier S, never forced into a building footprint
- 74001204 Tamaya — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001205 Cochiti Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000926 Jemez Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002569 Abenicio Salazar Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
