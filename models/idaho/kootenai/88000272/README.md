---
nrhp_ref: '88000272'
name: Gray, John P. and Stella, House
state: idaho
county: kootenai
city: Coeur d'Alene
address: 521 S. Thirteenth St.
gers_id: e6cec4d1-9fef-4beb-984b-454dea242df0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.76823542
lat: 47.66896168
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000272
sculpt: sculpt.py
anchor:
  lon: -116.76823542
  lat: 47.66896168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000084d151b32c315dc083520f2ca2d54740b988efc42c315dc04489963c9ed54740571a42df27315dc0f15c29159ed547402163a4cd27315dc03026a204a2d5474084d151b32c315dc083520f2ca2d54740
  bbox:
  - -116.7683575
  - 47.6688868
  - -116.7680544
  - 47.6690116
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000272 — Gray, John P. and Stella, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story Tudor Revival wood-frame house, long rectangular plan 120ft horizontal axis, projecting gabled pavilions, tall central cross gable above main ridge, dark vertical half-timbering against white plaster, entrance pavilion offset west of central cross gable with leaded sidelights and bellcast roof on carved brackets, large leaded window panel second story, second small cross gable west forming T wing attached at second story only over open porte-cochere, east wing shorter, timbering upper third of facades, wood-shingle roof, leaded lights. Photo from north.

## Match decision

nearest candidate score20.9 dist19.1m area297.6m2 bbox22.7x13.8m is shorter than documented 36.6m axis (porte-cochere/open wing likely unfootprinted); identity assumptive, flagged unsure-match. Chosen e6cec4d1-9fef-4beb-984b-454dea242df0 v4 score 20.9, dist 19.1 m,
area 297.6 m2. Anchor = footprint ring vertex-mean (-116.76823542, 47.66896168),
never the NRHP point (-116.76804906499996, 47.66917998500003).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 6.4 m / total 10.0 m from nomination form, documented dimensions
and photo proportion. Wall [0.94, 0.94, 0.92, 1], roof [0.34, 0.3, 0.27, 1], accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Roof pavilions simplified to documented forms on the assumptive (unsure-match) footprint: one long main gable, one projecting central cross gable, lower hipped entrance pavilion west of it with leaded panel, west T wing at second story only over open porte-cochere on grounded columns, regular half-timbering upper front. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: unsure-match. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive match 19.1m away, shorter than documented 120ft axis; roof pavilions chaotic
footprintProblem: unsure-match
Final scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Roof pavilions simplified and porte-cochere opened on columns, but half-timbering is faint lines, entrance pavilion weak, and assumptive footprint is shorter than documented 120ft axis
footprintProblem: unsure-match
