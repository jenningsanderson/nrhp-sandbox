# Columbia County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-columbia-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 15 · packages built: 15 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 20, "finished": 14, "held": 1, "queued": 0, "unmatched": 5, "publishableRefs": 14}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74001949](74001949/README.md) | Dayton Depot | Dayton | `54e0546b-f2fc-4012-ad7e-65b221316434` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [75001845](75001845/README.md) | Columbia County Courthouse | Dayton | `c9a59524-9f39-4d18-8d32-cd9f4533b2cb` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}] |
| [78002739](78002739/README.md) | Bank of Starbuck | Starbuck | `53723b24-3983-4b26-a91b-8ea8a2cbd251` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}] |
| [86001516](86001516/README.md) | Bishop, A. H., House | Dayton | `a8df9cb3-344c-47bf-8f0d-aefdf67449d9` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [86001517](86001517/README.md) | Brining, John, House | Dayton | `0103dec9-d566-463d-b7f8-9383ff6b9b05` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [86001519](86001519/README.md) | Dexter House No. 1 | Dayton | `9215aa8c-1e76-49f1-a30a-5dc320de43da` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [86001520](86001520/README.md) | Dexter House No. 2 | Dayton | `f7c4c4aa-cb69-4002-99fd-c50916f881df` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [86001522](86001522/README.md) | Flintner, Frank, House | Dayton | `c0b69cf0-686f-4b13-8dbd-e25441353190` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [86001524](86001524/README.md) | Weinhard, Jacob, House | Dayton | `dea0a14c-863e-4d0e-bf64-39ac5dfa3492` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [86001525](86001525/README.md) | Israel, Grover J., House | Dayton | `28eff408-580e-4c14-ac02-08fed0970f0c` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [86001526](86001526/README.md) | Kelley, Mancel, House | Dayton | `dc9366ea-dac3-426c-9303-b5e8c60fc89f` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [86001528](86001528/README.md) | Mill House | Dayton | `ab6223fd-0b01-4502-b336-65b0efd9f2a4` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [86001530](86001530/README.md) | Nilsson, Andrew, House | Dayton | `5e233f19-c6c3-41f6-8e06-ba902f706155` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}] |
| [86001531](86001531/README.md) | Pietrzycki, Dr. Marcel, House | Dayton | `198fdd5e-af59-43c4-8074-eb70d11acecd` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}] |
| [86001532](86001532/README.md) | Thronson, J. A., House | Dayton | `1c8bc309-f5da-4453-a7bb-0c24dffc4bc6` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |

## Census refs without a sculpt script yet

- 82004207  — status unmatched, held: —
- 86001514  — status unmatched, held: —
- 86001515  — status unmatched, held: —
- 92001589  — status unmatched, held: —
- 99000567  — status unmatched, held: —

## Unmatched tier review (2026-12-29, these counties only)

Tier S = district/site/non-building, do not force footprint. Tier A = building near-miss score>=31, batch review only. Tier B = score 15-31. Tier C = score<15/none/remote. No rematch auto-accepted; tier recorded in index metadata.unmatchedTierReview.

Counts: S=3 A=1 B=0 C=1

- Tier S: 99000567 Downtown Dayton Historic District, 86001515 South Side Historic District, 86001514 Washington Street Historic District
- Tier A: 92001589 Guernsey--Sturdevant Building (31.5)
- Tier C: 82004207 Snake River Bridge

Notable: 92001589 Guernsey--Sturdevant (31.5) ambiguous near candidates 9.8/13.0/14.3m — batch review, do not auto-accept.
