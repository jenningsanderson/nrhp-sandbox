# Churchill County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-churchill-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 16, "finished": 5, "held": 5, "queued": 0, "unmatched": 6, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000822](01000822/README.md) | Douglass, Robert L., House | Fallon | `7887a68f-5c33-497d-a036-c46aaa5c42ad` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/3 = 3.30'}] |
| [01001546](01001546/README.md) | Churchill County Jail | Fallon | `119953e0-d119-404d-bb56-baefab8dd5e6` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3.5/4/3 = 3.70'}] |
| [01001547](01001547/README.md) | Hazen Store | Hazen | `49918eae-4839-4eab-8739-631f75e54185` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2 = 3.10'}] |
| [03000413](03000413/README.md) | Holy Trinity Episcopal Church | Fallon | `c4ffd948-b23f-4aed-b9c5-fff6ff06ab74` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/4/4 = 3.90'}] |
| [04001197](04001197/README.md) | Fallon City Hall | Fallon | `784d6f23-0fa6-4f3f-952b-b1ab8cafbe93` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/4/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/2.5 = 3.20'}] |
| [06000109](06000109/README.md) | Federal Building and Post Office | Fallon | `d4905fbc-c62c-48f6-803a-cad97b188483` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/4/4 = 3.90'}] |
| [08000509](08000509/README.md) | Cottage Schools, The | Fallon | `029e0b8f-6920-4fd5-98a5-0ddcb617772c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/4/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/4/3.5/4/3 = 3.60'}] |
| [89000055](89000055/README.md) | Harmon School | Fallon | `8dc67b35-d930-4521-92eb-bd93e3094f76` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/4 = 3.80'}] |
| [90000715](90000715/README.md) | Oats Park Grammar School | Fallon | `ba1cc4d5-9862-4d04-adc9-8d0646d76b80` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/2.5/4/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3/2.5 = 2.90'}] |
| [92001258](92001258/README.md) | Churchill County Courthouse | Fallon | `17e6a3ff-7a24-4768-b320-3191df7a3f2a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/2.5/4/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/4/2.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 100004098 Maine Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000796 Douglass-Frey Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000762 Cold Springs Station Site — status unmatched, held: site: tier S, never forced into a building footprint
- 76001140 Humboldt Cave — status unmatched, held: site: tier S, never forced into a building footprint
- 81000380 Carson River Diversion Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000381 Lahontan Dam and Power Station — status unmatched, held: structure: tier S, never forced into a building footprint
