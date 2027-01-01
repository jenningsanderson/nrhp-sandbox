---
nrhp_ref: '80001009'
name: Dade County Courthouse
state: georgia
county: dade
city: Trenton
address: Courthouse Sq.
gers_id: 2371964f-5cea-4e1d-bd68-93ac56a5200f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -85.50930428
lat: 34.87222925
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001009
sculpt: sculpt.py
anchor:
  lon: -85.50930428
  lat: 34.87222925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000048348122966055c0e633ea6ba76f4140171a3ed8986055c00e65a88aa96f4140168733bf9a6055c071299dfea26f41401101e209986055c048f8dedfa06f414048348122966055c0e633ea6ba76f4140
  bbox:
  - -85.509445
  - 34.872097
  - -85.5091635
  - 34.8723615
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7ea453e9-37c2-4583-896e-1bcd7c5c23ed
  judge_agent: af25f5ea-612d-480f-9311-b79bd9ebb779
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001009 — Dade County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge. Stage-3 judge (JUDGE.md): 2.80 HELD, largest discrepancy: cross-plan centre projection a large triangular prism, stepped end gables mangled.

## Evidence

1926 Dade County Courthouse, Trenton (Georgia Courthouses thematic nomination): Carpenter Style, brick/concrete facade, cross plan, two stories over basement, stepped gables at each end, paired rectangular windows encircling the structure with one brick-and-stone lintel per pair (striped effect, white stone end voussoirs/keystone emphasized), projecting square pillars emphasizing the ends, interior chimneys, knee-high rock wall around square (not modelled). Photos PDF not digitized; Mapillary panorama search 400 m returned none, so text-only evidence.

## Match decision

Chosen score 90.0 point-in-footprint, dist 0.0 m, area 409.4 m2, margin 75.4 over Dade County Public Library candidate (explicitly rejected by name/distance); 24.7x17.2 m rotated rectangle fits cross-plan courthouse. Identity confidence high, form confidence lower (no photos).
Chosen GERS `2371964f-5cea-4e1d-bd68-93ac56a5200f` v1, score 90.0, dist 0.0 m,
area 409.4 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-85.50930428, 34.87222925), never the NRHP point
(-85.50924662499995, 34.87230445200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses/roof/towers as documented (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/cupola/spire/signage as documented;
   lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): cross projection shallowed (±10.1→±9.4 m) and its roof lowered (ridge 10.4→9.6 m), stepped gables rebuilt as a clean inset three-step profile + cap, end pillars slimmed/lowered; text-only form kept simple, no new ornament.
   Regression check vs stage-3: change is targeted at the discrepancy only; window/bay regularity preserved, no complexity without evidence.

Eave 7.6 m / total 11.2 m from two stories over basement + stepped-gable proportion; no Overture height.
Gaps/inference: TEXT-ONLY: roof material/colour, entrance position (assumed centre of SE long facade), exact bay count, stepped-gable profile and cross-plan projection depth are inferred from the brief survey text; judge should weight accordingly.

## Judge reviews

# Judge review - 80001009 (Georgia j-ga1, independent judge, local only)

Scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: cross-plan centre projection renders as a large triangular prism/gable wall and stepped end gables are mangled, overwhelming the two-story brick block
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga1 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Text-only evidence (Photos PDF not digitized, no Mapillary panoramas per README), judged against Section 7 survey text. Point-in-footprint identity is high-confidence and paired rectangular windows encircling the building, end pillars, interior chimneys and raised basement are attempted. However the render's cross-gable projection and stepped-gable boxes produce broken triangular geometry not described in the text, entrance position is assumed, and brick-and-stone paired lintels/striped effect are only generic bands. Brick/concrete palette is plausible but roof colour/material is inferred with no photo.
Regression/detail check: paired windows are regular, but added cross/stepped complexity without photographic evidence is itself the regression; no signage/dormers invented, chimneys present. Simplify projection/stepped gables to clean readable forms before re-judge.

## Re-judge (Georgia rj-ga1, separate independent judge, local only)

Final scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: cross-plan centre projection still renders as a large triangular prism/gable wall overwhelming the block and the stepped end gables remain illegible, despite the stage-5 shallowing
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. TEXT-ONLY evidence (Photos PDF not digitized, no Mapillary per README): re-read survey text, viewed fresh stage-5 render vs stage-3; candidate.gltf = rounds/stage-5.gltf. Point-in-footprint identity high-confidence; paired encircling windows, end pillars, interior chimneys and raised basement attempted, but projection/stepped-gable geometry is not cleanly readable and entrance position/roof colour are inferred.
Regression/detail check: paired windows regular; the cross/stepped complexity without photographic evidence remains the defect, no signage/dormers invented. Next fix must simplify to clean readable projection and stepped-gable forms. Sculpt.py not edited.
