---
nrhp_ref: '85002093'
name: Cedar Mountain School
state: idaho
county: kootenai
city: Athol
address: Parks and Lewellyn Creek Rd.
gers_id: b40f1c55-6d4b-488e-b4c4-3f617203bf6a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.63626814
lat: 47.925882560000005
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002093
sculpt: sculpt.py
anchor:
  lon: -116.63626814
  lat: 47.925882560000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000038f6ecb9285dc0a697bd1182f6474020741ab3b6285dc01de2c4fc81f64740fcf95ba7b6285dc04b88033285f64740a71da3e1b9285dc0d43dfc4685f647400038f6ecb9285dc0a697bd1182f64740
  bbox:
  - -116.636348
  - 47.9258419
  - -116.6361483
  - 47.9259423
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002093 — Cedar Mountain School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

18x24ft one-room wood-frame school, gable roof corrugated metal, narrow shiplap, brick chimney west half of front interior wall, bank of large double-hung windows across two-thirds of east wall, open front porch with plain railing and 3-tread stair, no belfry or porch roof. Photo from southeast.

## Match decision

top candidate score38.1 dist1.9m area159m2; outline 14.9x11.1m is far larger than documented 5.5x7.3m school, so massing fills outline extent and scale is flagged too-big rather than inset. Chosen b40f1c55-6d4b-488e-b4c4-3f617203bf6a v4 score 38.1, dist 1.9 m,
area 159.0 m2. Anchor = footprint ring vertex-mean (-116.63626814, 47.925882560000005),
never the NRHP point (-116.63612393399995, 47.925894319000065).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 3.4 m / total 6.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.93, 0.91, 1], roof [0.62, 0.64, 0.65, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Inset documented 18x24ft (5.5x7.3m) school inside 159m2 outline on low footprint plinth, steeper 43-degree gable, open porch deck/rail with no porch roof or floating columns, east window bank on inset face. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 3/3.5/3.5/3.5/1.5 = 3.00
Verdict: HELD
Largest discrepancy: Footprint 159m2 vs documented 18x24ft school; model ~2x scale with shallow roof pitch
footprintProblem: too-big
Final scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: Documented 18x24ft school now inset at correct scale with steep gable, east window bank and open porch, but it sits on a huge tan plinth in the 159m2 outline and walls read grey patterned rather than white shiplap
footprintProblem: too-big
