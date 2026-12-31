---
nrhp_ref: '15000577'
name: KCS Railway Depot
state: oklahoma
county: adair
city: Stilwell
address: 1 S. US 59
gers_id: 9365eae6-8cc7-4a34-8289-4a236cac58fa
overture_version: 2
status: finished
held_reason: null
lon: -94.62582932
lat: 35.81391341
eave_height_m: 4.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000577
sculpt: sculpt.py
anchor:
  lon: -94.62582932
  lat: 35.81391341
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000003ae7a7380ea857c04b75012f33e8414004fcbf8f0fa857c08185820827e84140b7088cf50da857c0f240649126e84140ed1eea880da857c06f905a7226e8414053a5773b0ca857c0b1f8f2a732e841401700f4450ca857c06f3777aa32e84140e2e995b20ca857c0c868d3c732e841403ae7a7380ea857c04b75012f33e84140
  bbox:
  - -94.6259498
  - 35.8136733
  - -94.6257466
  - 35.814062
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000577 — KCS Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized, nomination Text PDF photo viewed (west elevation): 1915 Mission combination depot 129x26ft one-story reddish-brown brick, full hipped roof (orig red tile, now composition shingles) 6ft overhang unboxed eaves wood brackets, pent/visor at gable ends with semicircular louvered vent + shaped parapet, east wall 6ft projecting bay (13ft wide) viewing tracks, passenger north / freight south, multi-light double-hung windows pairs/groups, panel doors with 3x3 transoms, wood-plank sliding freight doors, two brick chimneys, brick + wood platforms. Frame u north, +v west/street front.

## Match decision

Chosen GERS `9365eae6-8cc7-4a34-8289-4a236cac58fa` v2, score 90.0, dist 0.0 m,
area 468.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint; 41.8x11.8m vs nomination 39.3x7.9m (width incl overhang/platform in ML footprint).
Anchor = footprint ring vertex-mean (-94.62582932, 35.81391341), never the NRHP point
(-94.62585899999999, 35.81384700000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 80.7°,
   u -26.1..15.7 m, v -5.0..6.8 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): projecting bay front/side lights, pent visors + shaped parapets + larger louvered vents at ends, sign board, denser eaves brackets. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 4.0 m / total 6.6 m from nomination form and photo
proportion. Palette WALL [0.5, 0.27, 0.2, 1] / ROOF [0.45, 0.32, 0.24, 1] / ACCENT [0.85, 0.8, 0.7, 1],
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 15000577 KCS Railway Depot
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint width includes overhang/platform vs 129x26ft nomination; east projecting bay, pent visors/louvered vents and shaped parapets weak.
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Mission brick depot, full hip roof wide overhang, passenger/freight ends, paired windows, sliding freight doors and chimneys present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimneys present; openings regular, signage absent; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: footprint width includes overhang/platform; projecting bay/visors/vents/parapets now read.
footprintProblem: too-big
