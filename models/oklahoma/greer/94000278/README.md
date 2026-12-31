---
nrhp_ref: '94000278'
name: Mangum Armory
state: oklahoma
county: greer
city: Mangum
address: 115 E. Lincoln St.
gers_id: 9a215043-97f1-41ba-a3d3-040b87abdcaf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.50328312
lat: 34.87258788
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000278
sculpt: sculpt.py
anchor:
  lon: -99.50328312
  lat: 34.87258788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005439ed2939e058c0c5538f34b86f4140f530b43a39e058c05ed5592db06f4140cb9d996038e058c08e59f624b06f41409c19fd6838e058c08b389d64ab6f4140bce82b4833e058c049490f43ab6f414004af963b33e058c0ffcc203eb06f41400aa0185932e058c02f51bd35b06f414069a8514832e058c0b4e89d0ab86f41405439ed2939e058c0c5538f34b86f4140
  bbox:
  - -99.503493
  - 34.872414
  - -99.503069
  - 34.872809
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000278 — Mangum Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting judge; barrel roof approximated. No judge scores claimed.

## Evidence

1935-37 WPA one-story native sandstone armory about 140x125 ft, T-plan: flat-roof south administrative section, barrel-roof north drill hall about 20 ft wider, pedimented corner towers/pilasters, tall stepped parapet over arched south entry flanked by pedimented piers, tall vertical metal-frame windows, west overhead vehicle doors, stone incisions. Photo viewed (south front, central stepped entry, corner towers). Barrel roof approximated with gable vault profile.

## Match decision

Chosen candidate 0 score 90 point-in-footprint area 1496.2m2 T-shaped outline matching documented plan. Chosen GERS `9a215043-97f1-41ba-a3d3-040b87abdcaf` v1, score 90.0, dist 0.0 m, area 1496.2 m², sources OpenStreetMap. Anchor = footprint ring vertex-mean (-99.50328312, 34.87258788), never the NRHP point (-99.50323760699996, 34.87272149100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 3/3/3/4/4 HELD): barrel drill-hall roof as four shallow segments peaking 9.4m (was steep gable 10.6m), corner towers confined to four documented corners and lowered, junction towers removed.

Heights eave 6.2 m / total 9.4 m from story count and photo proportion. Palette wall [0.76, 0.68, 0.55, 1], roof [0.5, 0.47, 0.43, 1], accent [0.35, 0.3, 0.25, 1], texture stone. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 94000278

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: barrel-roof drill hall rendered as steep gable vault and six pyramid-capped corner towers exaggerate/invent silhouette vs low south-front photo
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

T-plan sandstone massing, flat south administrative section, stepped central parapet over arched entry, tall vertical windows and T footprint (point-in, 1496.2m2) are right. Lower/round drill-hall roof, confine pedimented towers to documented corners, check west vehicle doors. Regression/detail: windows regular, no signage/chimneys invented.
