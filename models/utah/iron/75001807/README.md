---
nrhp_ref: 75001807
name: Smith, Jesse N., House
state: utah
county: iron
city: Parowan
address: 45 W. 100 South
gers_id: 87b40d7d-db7e-4868-a7ed-2be3ca2b2645
overture_version: 1
status: held
lon: -112.82839455
lat: 37.840048124999996
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001807.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001807.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001807
anchor:
  lon: -112.82839455
  lat: 37.840048124999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b6f63e5505355cc02b35d65988eb4240b6f63e5505355cc08c1b6d0b85eb4240ec40e77f03355cc0f75b960a85eb4240ec40e77f03355cc02b35d65988eb4240b6f63e5505355cc02b35d65988eb4240
  bbox:
  - -112.8284505
  - 37.8399976
  - -112.8283386
  - 37.8400986
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
---

# 75001807 — Smith, Jesse N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Jesse N. Smith House 1856-58, 45 W 100 South, Parowan: 2-story stuccoed adobe I-house facing north to town square, rock basement, 1865 rear lean-to (modified saltbox profile, same roof pitch), symmetrical front: centered door, 2 large flanking lower windows, 3 upper 6/6 double-hung, wood lintels/sills, moulded skirted cornice with slight gable returns, 2 gable-end chimneys, full-length front porch with lathe-turned posts/simple entablature/boxed soffit, exposed adobe lower front wall. Text Section 7 + Photo p.1 (front, looking north to south) viewed.

## Match decision

Point-in-footprint top candidate 87b40d7d (score 90, 110 m2, 9.8x11.2 m) rectangle matching I-house+lean-to+porch; margin large.
Anchor = footprint ring vertex-mean (-112.82839455, 37.840048124999996),
never the NRHP point [-112.82841098299997, 37.84005263600005]. Footprint 109.8 m2, dist 0.0 m,
score 90.0, sources ['Esri Community Maps'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.2 m. Eave 5.6/ridge 8.2 m from photo (2-story I-house, saltbox lean-to); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Removed facade-covering panel; exposed adobe now a low front band over rock basement, symmetrical north front (centred door, flanking lower windows, 3 upper 6/6) with wood lintels/sills and cornice returns, full-length porch entablature/boxed soffit/extra lathe posts/rail, regular side/rear sash and gable discs, saltbox lean-to retained; dark glass, panelised walls.

## Judge reviews

# Judge review — 75001807 Smith, Jesse N., House (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Front symmetry is not legible: centred door, 2 large lower windows, 3 upper 6/6 sash and full-length lathe-post porch are token/absent in the render, openings are sparse diamonds.
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Build north front exactly: centred door, flanking lower windows, 3 upper 6/6, wood lintels/sills, skirted cornice with gable returns.
2. Extend porch full-length with lathe-turned posts, entablature and boxed soffit; keep saltbox lean-to pitch continuous at rear.
3. Show stuccoed adobe with exposed adobe lower front wall and rock basement; 2 gable-end chimneys.

## Re-judge — stage 5 (independent, 2026-12-30)

Independent re-judge (did not sculpt/fix/judge this model originally).
Rendered `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
and `rounds/stage-3.gltf` with `pipeline/render_gltf_png.py`; compared
against cache-ut2 nomination Photos/Section 7 evidence, README
(incl. Stage 5 notes) and prior JUDGE.md above. Wall texture/colour
judged from embedded texture + sculpt palette (PNG renderer does not
draw wall texture and triangulates panels); massing/openings/features
from render. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Front symmetry/full-length porch not legible in render viewpoint and side openings remain sparse/irregular vs symmetrical 3-upper/2-lower front in photo.
footprintProblem: none
Regression check: No regression vs stage-3: facade-covering panel removed, exposed adobe band and porch entablature added; side bay rhythm still weak.
