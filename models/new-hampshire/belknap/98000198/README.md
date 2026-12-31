---
nrhp_ref: 98000198
name: New Hampton Town House
state: new-hampshire
county: belknap
city: New Hampton
address: Jct. of Town House Rd. and Dana Hill Rd.
gers_id: 09e4124c-b830-440c-9328-4d8a6c2e8e7f
overture_version: 2
status: finished
held_reason: null
lon: -71.628180525
lat: 43.624198375
eave_height_m: 4.7
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000198
sculpt: sculpt.py
anchor:
  lon: -71.628180525
  lat: 43.624198375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004f85895036e851c084680822e6cf454098f5076f34e851c07ab2518ce2cf4540c3386ee731e851c0a8ce5955e5cf454045285bc933e851c01ec539eae8cf45404f85895036e851c084680822e6cf4540
  bbox:
  - -71.6283151
  - 43.6241012
  - -71.6280459
  - 43.6242955
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2da68ff-235b-4664-9f42-52e2b6b5d0d5
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000198 — New Hampton Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

Town House: tall 1.5-storey gable main block, south lateral facade to common, 5 bays: 4 large 20/15 windows in pairs with board shutters, central 6-panel entry flanked pilasters, 1-storey gabled porch octagonal tapered pillars granite slab/step, sign above entry (lettering not modelled); E/W gable ends 4x 20/15 paired + 15/15 gable window; wide corner pilasters, box cornice returns, brick chimney each ridge end, clapboard/asphalt; rear north 3 one-storey shed additions (kitchen/stage taller centre/privy) novelty siding corrugated metal roofs. Photo 1 viewed.

## Match decision

confident: top score 86 name-sim 1.00 dist 4.0m, 237m2 rectangle main+rear additions. Chosen GERS `09e4124c-b830-440c-9328-4d8a6c2e8e7f` v2, score 86.0,
dist 4.0 m, area 237.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.628180525, 43.624198375), never the NRHP point
(-71.62823321499997, 43.62430045900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at 37°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.

White clapboard, dark roof, dark glazing/shutters. Heights eave 4.7 m /
total 8.3 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 98000198 New Hampton Town House
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Add both board shutters per window, octagonal tapered porch pillars and Town House sign panel.
footprintProblem: none
Tall 1.5-story gable main block and three rear shed additions match named footprint.
South five bays with paired large windows/center entry and gable-end four-plus-attic rhythm are regular.
Gabled porch, corner pilasters, cornice and ridge-end chimneys present; shutters are one-sided boxes.
Exact-name confident match; footprint 4.
