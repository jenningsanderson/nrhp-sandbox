---
nrhp_ref: 01001119
name: Durango High School
state: colorado
county: la-plata
city: Durango
address: 201 E. 12th St.
gers_id: 5dece7ba-4fe8-4492-9ec7-47811f755d33
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87813466
lat: 37.276838175
eave_height_m: 11.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001119
sculpt: sculpt.py
anchor:
  lon: -107.87813466
  lat: 37.276838175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000d2d6d2ed36f85ac006103e9468a3424049dcbea236f85ac0e1eb6b5d6aa34240c366800b32f85ac0c520b07268a34240933e085c32f85ac0a855f48766a342404662ddd330f85ac0b4a789e365a34240b2ed597c2ff85ac04bd86d066ea342402244431031f85ac027440aaf6ea34240b7312c3531f85ac08033e7cf6da34240a508ba0732f85ac08cc7fb276ea34240bddaf6e230f85ac041cf0b1c75a34240db1e189b31f85ac029e9616875a34240f36382d030f85ac07a0327367aa34240a5c0029832f85ac0df24bcf37aa3424021808a9933f85ac0957142d774a34240924fd9fa33f85ac07d5d86ff74a342403860fcd934f85ac020819ab56fa342409765998f35f85ac0089bf00170a34240f151da7635f85ac085d0419770a3424085f46ff236f85ac06741cd3571a3424090ca034738f85ac07108b02369a34240d2d6d2ed36f85ac006103e9468a34240
  bbox:
  - -107.8784349
  - 37.2765469
  - -107.8778983
  - 37.2771897
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001119 — Durango High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; north wing step-down simplified. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Classical Revival 3-story (north wing steps to 1) buff brick school, concrete foundation, flat roofs with balustrades, terra-cotta copings/curved parapet over main entry, terra-cotta ornament. Photo 1 viewed: symmetrical brick school, arched central entry.

## Match decision

Chosen GERS `5dece7ba-4fe8-4492-9ec7-47811f755d33` v2, score 90.0, dist 0.0 m,
area 1497.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in score90.
Anchor = footprint ring vertex-mean (-107.87813466, 37.276838175), never the NRHP point [-107.87820582599994, 37.276821279000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.8×30.7 m block on footprint axes (u at 75.2°,
   front at +v), flat roof, eave 11.0 m / total 12.0 m.
2. Openings/features: 7 front bays, 3 floor(s), features: parapet steps arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 01001119 Durango High School

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Classical Revival identity missing: curved parapet over arched main entry, balustrades, terra-cotta ornament and north-wing step-down lost; flat roof renders as a shallow red pyramid over a regular-bay block.
footprintProblem: complex footprint rectangle; north wing step-down simplified
