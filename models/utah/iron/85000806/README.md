---
nrhp_ref: 85000806
name: Modena Elementary School
state: utah
county: iron
city: Modena
address: Off UT 56
gers_id: 725760ac-d84c-49c8-bb93-40c7ebfdf569
overture_version: 3
status: held
lon: -113.92542225833334
lat: 37.800119841666664
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000806
anchor:
  lon: -113.92542225833334
  lat: 37.800119841666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008347c08d397b5cc0cfa854e46be642402a13c8363a7b5cc039f7b2486ee642404d7045bd3b7b5cc098bd6c3b6de642406bd1a7fa3a7b5cc0a65df1796ae6424059631a973b7b5cc0a6d3ba0d6ae642407737aa2e3b7b5cc07150679368e642403baccb843a7b5cc0d615d80869e64240e8de1edf397b5cc0fb8161af66e6424078b6476f387b5cc08f83b7ac67e6424084a6800f397b5cc076210cf269e64240969e44df387b5cc02351c3126ae64240c5da2967397b5cc0699b2cff6be642408347c08d397b5cc0cfa854e46be64240
  bbox:
  - -113.9255212
  - 37.8000087
  - -113.9253195
  - 37.8002406
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
---

# 85000806 — Modena Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Modena Elementary School 1935-36 WPA: narrow 1-story rock-faced ashlar, rectangular plan, symmetrical principal (east) facade, sharply pitched gable roof, central front entrance portico with elaborate decorative arch, sunburst wood inset, stone in portico gable with name 'Modena', 1936 keystone, boarded windows in photo, excellent original condition. Text description + Photo p.1 (east facade) viewed.

## Match decision

Top candidate 725760ac (1.5 m, score 38.5, 238 m2) rotated outline with east portico notch; score>=34 with margin, size/orientation converge.
Anchor = footprint ring vertex-mean (-113.92542225833334, 37.800119841666664),
never the NRHP point [-113.92550218499997, 37.80014672600004]. Footprint 237.8 m2, dist 1.5 m,
score 38.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.2 m. Eave 3.8/sharp ridge 6.2 m from photo (1 story stone school); Overture height 4.3 m between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Built symmetrical east facade with enlarged central portico (decorative arch door, sunburst disc, name-stone panel, keystone, pilasters, steps), regular boarded window openings (dark sash with board strips) on all elevations, rock-faced ashlar coursing and bay pilasters dividing the long narrow plan, sharpened portico gable; dark glass, panelised walls. Footprint length retained as matched with bay subdivision labelled.

## Judge reviews

# Judge review — 85000806 Modena Elementary School (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 1/5
- Features: 1/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/1/1/3/3 = 2.00
Verdict: HELD
Largest discrepancy: Central entrance portico with decorative arch, sunburst inset, 'Modena' stone and 1936 keystone is absent, windows are sparse, and the 238 m2 / 27 m-long model contradicts the narrow 1-story school in the photo.
footprintProblem: too-big

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Reconcile footprint size/orientation: narrow rectangular plan with east portico notch should not produce a 27 m-long block.
2. Build symmetrical east facade with elaborate portico arch, sunburst wood inset, name stone and keystone.
3. Add regular (boarded in photo) window openings and rock-faced ashlar texture; sharpen gable pitch.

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

Re-judge scores: 2/3/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Long 238 m2 model/portico-at-end read contradicts narrow symmetrical east facade with central portico in photo; boarded windows and ashlar improved.
footprintProblem: too-big
Regression check: No regression vs stage-3: portico arch/sunburst/name-stone/keystone added and windows regular; massing/footprint length unresolved.
