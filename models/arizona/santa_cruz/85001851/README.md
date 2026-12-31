---
nrhp_ref: '85001851'
name: Arizona-Sonora Manufacturing Company Machine Shop
state: arizona
county: santa_cruz
city: Nogales
address: Grand Ave. at Arroyo Blvd.
gers_id: 5dd1c43c-5d54-4e77-9fe3-e036c3dbf1e2
overture_version: 2
status: finished
held_reason: null
lon: -110.93813988
lat: 31.33984836
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001851.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001851.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001851
sculpt: sculpt.py
anchor:
  lon: -110.93813988
  lat: 31.33984836
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000544cef2c0bbc5bc063601dc70f573f40b1a4dc7d0ebc5bc021d8a7d205573f40dc40cb040dbc5bc0dcb3531800573f405962afc10cbc5bc08ece54e300573f40a7a66e780bbc5bc0854ce8e4fb563f4000378b170bbc5bc0ae3b2707fd563f408ad816540abc5bc0f136250ffa563f40adf6b0170abc5bc086dc56c4fa563f40fb37d49409bc5bc00adb4fc6f8563f4002bc60cb06bc5bc0beae152301573f40c7b71c5407bc5bc02ea63e3503573f40670b08ad07bc5bc0762a2a2c02573f40544cef2c0bbc5bc063601dc70f573f40
  bbox:
  - -110.9383845
  - 31.3397335
  - -110.9379147
  - 31.3400845
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001851 — Arizona-Sonora Manufacturing Company Machine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1901 Arizona-Sonora Manufacturing Co. Machine Shop, 1.5-story 100x50ft Mission Revival fired-brick industrial, gable roof with monitor, corrugated sheet steel, parapet with rounded pediment at gable walls, large round-arch gable ventilators east/west, multiple freight doors north/south (paired windows modified), main original door west infilled, canopy over north loading dock, star tie-rod plates.

## Match decision

Chosen GERS `5dd1c43c-5d54-4e77-9fe3-e036c3dbf1e2` v2, score 38.4, dist 1.6 m,
area 828.4 m², sources OpenStreetMap, Microsoft ML Buildings. Score38.4 dist1.6m area828.4m2 margin 2.8 over 45.7m2 fragment; footprint larger than 100x50ft=465m2 core incl. dock/canopy zone, modelled as 28x15m shop block + north dock canopy within it, openings on shop walls only.
Anchor = footprint ring vertex-mean (-110.93813988, 31.33984836), never the NRHP point
(-110.93798959099996, 31.339919601000076).

## Model / stages / palette / heights

1. Massing: brick shop block gable+monitor roof, north loading dock canopy.
2. Openings/features: freight doors on long north/south walls, round-arch ventilators on gable ends.
3. Refinement: rounded gable pediments, tie-rod discs, dock columns.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-11,17] v[-13,2] m, u at 41.5°),
not on the full footprint bounding box. Heights eave 5.2 m / total 7.4 m:
Eave 5.2m/total 7.4m monitor from photo proportion; Overture ML height 3.94m rejected as too low for 1.5-story shop. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001851 (independent, az2-0 Santa Cruz)

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: footprint includes loading-dock/canopy zone so the shop block sits inside an oversize outline, and monitor roof is a plain box
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001851.png) and sculpt.py dimensions/openings; sculpt.py not edited.

28x15m brick shop, gable-plus-monitor roof, north dock canopy, four freight doors per long wall, round-arch gable ventilators, rounded pediment blocks and tie-rod discs match the form/photo well. Wall colour renders paler than fired brick. Detail check: freight-door rhythm regular; star tie plates simplified to discs.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.
