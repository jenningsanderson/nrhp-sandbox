# Chaves County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-chaves-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 22, "finished": 3, "held": 6, "queued": 0, "unmatched": 13, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001812](78001812/README.md) | White, James Phelps, House | Roswell | `96f0ddb0-aa81-4f51-b6df-c02557fe4890` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/4/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/3 = 3.40'}] |
| [85001544](85001544/README.md) | Massey, Louise, House | Roswell | `c8b44b1b-cc9e-40e3-8c50-a166b6a40ad2` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [85001545](85001545/README.md) | Saunders-Crosby House | Roswell | `565958aa-9585-4623-abd5-659a277e62a1` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3.5/3 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/4/3.5/3 = 3.40'}] |
| [85003594](85003594/README.md) | Goddard, Robert H., House | Roswell | `c08c2b41-fbab-4074-90d9-d8432f3f1d46` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/4/3 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/3 = 3.40'}] |
| [85003635](85003635/README.md) | Diamond A Ranch | Roswell | `d3840629-e64b-45a7-aeb7-e747d69fb0c6` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/3 = 3.50'}] |
| [85003639](85003639/README.md) | Milne--Bush Ranch | Roswell | `5346ccae-d76d-46bb-b73a-fa6c3b92e8a2` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [85003640](85003640/README.md) | Slaughter--Hill Ranch | Roswell | `47416b0f-282d-4df1-8e1f-393d7ea1ca41` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/3.5 = 3.70'}] |
| [85003641](85003641/README.md) | Urton Orchards | Roswell | `a1ab3ed2-35bf-4882-a7bf-869d84877e5b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [87000892](87000892/README.md) | Chaves County Courthouse | Roswell | `f9e69de9-3f51-44e8-9fca-16565a34b181` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/3/4/2 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2 = 3.00'}] |

## Census refs without a sculpt script yet

- 01001469 Downtown Roswell Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000702 Ozark Trails Marker at Lake Arthur — status unmatched, held: object: tier S, never forced into a building footprint
- 100001436 Roswell Artist-in-Residence Compound — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004221 Henge, The — status unmatched, held: structure: tier S, never forced into a building footprint
- 100009559 Federal Building and U.S. Courthouse — status unmatched, held: queued rematch: NRHP point in Albuquerque, wrong-city candidate rejected; needs Roswell point correction+rematch; nomination not digitized
- 85001543 Downtown Roswell Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003633 Flying H Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003634 CA Bar Ranch — status unmatched, held: queued rematch: nearest 89.7m/90m2 HQ not defensible
- 85003637 Garrett, Patrick Floyd, House — status unmatched, held: queued rematch: nearest 115.4m
- 85003638 Millhiser--Baker Farm — status unmatched, held: queued rematch: nearest 43.2m fragment rejected; next 135.6m
- 87000907 New Mexico Military Institute Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88003465 South Spring Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000737 Rio Felix Bridge At Hagerman — status unmatched, held: structure: tier S, never forced into a building footprint
