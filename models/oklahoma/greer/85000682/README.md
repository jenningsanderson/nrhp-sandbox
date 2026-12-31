---
nrhp_ref: '85000682'
name: Greer County Courthouse
state: oklahoma
county: greer
city: Mangum
address: Courthouse Sq.
gers_id: 547fd7bf-9fa4-44f7-be0b-9c51d62b4ee4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.50529203
lat: 34.87292605
eave_height_m: 13.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000682
sculpt: sculpt.py
anchor:
  lon: -99.50529203
  lat: 34.87292605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000df4037ea57e058c047b6a970ba6f4140eb611ee857e058c0d263a593b66f4140be20d8a752e058c00e20329bb66f4140d05db7ad52e058c0c7342e77c16f4140b5c189e857e058c08b78a16fc16f4140c1e270e657e058c0da9722afbd6f4140a92ad95658e058c046d84baebd6f41407fab2b5558e058c0b2f6d26fba6f4140df4037ea57e058c047b6a970ba6f4140
  bbox:
  - -99.5053918
  - 34.8727593
  - -99.5050449
  - 34.8730916
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 4.0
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

# 85000682 — Greer County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting judge; dome removed - intentionally absent. No judge scores claimed.

## Evidence

1906 three-story red brick courthouse, granite/limestone trim, elaborate copper dome removed in 1940s (not modelled), ground-floor arches framing windows all around, recessed front entrance with three granite archways and five granite steps, four Ionic stone columns above entrance each side, decorative brick window bays, modillioned stone cornice, partial attic story. Photo viewed (front/side, arched ground floor, columned upper front).

## Match decision

Chosen candidate 0 score 90 point-in-footprint area 1096.3m2, main block + west entry projection in outline. Chosen GERS `547fd7bf-9fa4-44f7-be0b-9c51d62b4ee4` v2, score 90.0, dist 0.0 m, area 1096.3 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.50529203, 34.87292605), never the NRHP point (-99.50520817199998, 34.872893661000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 2/4/3/4/4 HELD): removed invented hip roof/attic block; flat roof behind modillioned cornice (brackets), low set-back partial attic (total 14.6m), front+side triangular pediments, eight columns (four each side). No dome.

Heights eave 13.0 m / total 14.6 m from story count and photo proportion. Palette wall [0.56, 0.34, 0.29, 1], roof [0.38, 0.36, 0.34, 1], accent [0.8, 0.76, 0.68, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 85000682

Scores: 2/4/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: large hip roof plus central attic block invents silhouette: photo/text show modillioned cornice, partial attic visible from front and side triangular pediments, dome removed (correctly absent)
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Ground-floor arches all around, three granite entrance arches/five steps, columned upper front and regular upper bays match photo; point-in footprint strong. Only four columns total vs text four on each side, pediments missing. Regression/detail: arches/windows regular, no dome/statue/spire invented; roof is the regression to fix.
