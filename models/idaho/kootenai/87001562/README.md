---
nrhp_ref: '87001562'
name: Finch, John A., Caretakers House
state: idaho
county: kootenai
city: Hayden Lake
address: 2160 Finch Rd.
gers_id: 8a214df4-d4bd-4c51-b6d1-cd093f714ce3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.7574305
lat: 47.75830217272728
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001562
sculpt: sculpt.py
anchor:
  lon: -116.7574305
  lat: 47.75830217272728
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003a79910978305dc0c290306711e1474057d4bbd378305dc02dd1596611e14740213427d478305dc0de5bec5113e14740d819958a7c305dc0b5dc3e5013e1474079fa52897c305dc04d4464fd0be14740098d60e37a305dc04d4464fd0be147409d4c37e47a305dc0f20698f90ee1474075bcb84379305dc087c66efa0ee147403f1c244479305dc081d5ecdc0fe147406f19260978305dc01695c3dd0fe147403a79910978305dc0c290306711e14740
  bbox:
  - -116.7576014
  - 47.7581784
  - -116.7573264
  - 47.7584021
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001562 — Finch, John A., Caretakers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

One-story Swiss Chalet wood-frame caretaker house, L plan: ca1903-04 east-west wing approx25x42ft moderately pitched asphalt-shingle gable, projecting verges exposing rafters on decoratively sawed consoles, entry door on east gable flanked/above by ornamentally trimmed windows under shed-roofed porch cover, similar west gable without porch, horizontal shiplap rustic siding, false double-notched corner timbering, north facade four ornamentally trimmed windows under gable dormer breaking north slope. Photo from northwest in snow.

## Match decision

top candidate score36.3 dist3.7m area336.8m2 L-ish outline larger than documented wing; both wings laid to outline, split inferred. Chosen 8a214df4-d4bd-4c51-b6d1-cd093f714ce3 v4 score 36.3, dist 3.7 m,
area 336.8 m2. Anchor = footprint ring vertex-mean (-116.7574305, 47.75830217272728),
never the NRHP point (-116.75751491899996, 47.75814492000006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 3.8 m / total 7.0 m from nomination form, documented dimensions
and photo proportion. Wall [0.45, 0.36, 0.27, 1], roof [0.38, 0.35, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Documented 25x42ft (7.6x12.8m) east-west chalet wing dominant inside 336.8m2 outline on low plinth, L wing shortened/lowered with windows (no long blank invented wing), east-gable entry under bracketed shed cover, north dormer breaking slope, corner timbering and eave brackets. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: 336.8m2 L outline far exceeds documented 25x42ft wing; long blank second wing invented to fill it
footprintProblem: too-big
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Documented chalet wing dominant with north dormer and shortened L wing, but roof mass is heavy, corner timbering/brackets barely read, and outline far exceeds 25x42ft wing
footprintProblem: too-big
