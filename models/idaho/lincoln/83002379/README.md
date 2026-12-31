---
nrhp_ref: '83002379'
name: Murphy, W. H., House
state: idaho
county: lincoln
city: Shoshone
address: 607 S. Greenwood St.
gers_id: 3ca96b2d-b8c6-4528-a22d-f456f00630cf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.409082
lat: 42.9314515
eave_height_m: 3.5
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002379
sculpt: sculpt.py
anchor:
  lon: -114.409082
  lat: 42.9314515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007c7bd7a02f9a5cc076a73b4f3c7745408ecc237f309a5cc01807978e397745407235b22b2d9a5cc0f0a7c64b3777454060e4654d2c9a5cc04d486b0c3a7745407c7bd7a02f9a5cc076a73b4f3c774540
  bbox:
  - -114.40921
  - 42.931375
  - -114.408954
  - 42.931528
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002379 — Murphy, W. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Approx 28x48 ft one-story house, shingled hipped roof close eaves exposed rafters, curvilinear metal finials at roof points, full inset porch ~8 ft wide across narrow facade, battered stone corner piers, square piers flanking centred entrance with concrete caps, door offset right flanked by two windows, wide double-hung sash with 12-pane top sections, white concrete lintels/sills, enclosed rear porch + second enclosed porch extension. Photo from west viewed.

## Match decision

Nearest 16.3 m assumptive, 18.2x10.2 m/187 m2 exceeds documented 14.6x8.5 m - includes enclosed rear porches/overshoot, too-big; modelled documented house + rear porch extension inset. Other candidates are garage/neighbours. Chosen GERS `3ca96b2d-b8c6-4528-a22d-f456f00630cf` v2, score 23.7, dist 16.3 m, area 186.6 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.409082000, 42.931451500), never the NRHP point (-114.40925319599995, 42.93129643700007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at -24.7 degrees, 18.2x10.2 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.5 m/total 5.8 m one-story hip from photo.
Wall [0.17, 0.15, 0.14, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Front at west end (u-); finials simplified small. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.50, footprintProblem: too-big)

8 ft inset porch: recessed back wall, floor/beam, battered corner + square entrance piers, concrete caps seating columns (no floating caps); rear porches lava/demoted/openings; curvilinear finials; 12-pane top sash. Cap: too-big.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002379 Murphy, W. H., House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Hipped roof and dark lava walls present, door offset with windows, side windows plain-ish. But battered stone corner piers, square piers flanking entrance, inset porch depth and concrete caps are not modelled (caps float as tabs), rear enclosed porches become a blank cream block, finials are tiny pegs, window grids read 4-pane not 12-pane top sections. Footprint too-big vs 28x48 ft, capped.

Fix instructions: 1. Build 8 ft deep inset porch across narrow facade with battered stone corner piers and square piers flanking centred entrance. 2. Remove floating caps or seat them on piers. 3. Model enclosed rear porches in lava/compatible material, not blank cream. 4. Curvilinear finials at roof points; sash with 12-pane top only.

Scores: 2.5/3/2/2.5/2.5 = 2.50
Verdict: HELD
Largest discrepancy: Full inset porch across narrow facade is missing — front is a flat wall with floating cream pier caps.
footprintProblem: too-big

Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Inset porch remains shallow with token piers/caps rather than full battered corner and square entrance piers.
footprintProblem: too-big
