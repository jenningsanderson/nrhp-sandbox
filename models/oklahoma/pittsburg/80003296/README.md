---
nrhp_ref: '80003296'
name: St. Joseph's Catholic Church
state: oklahoma
county: pittsburg
city: Krebs
address: Off OK 31
gers_id: 875db3b9-99bb-4b08-b923-64506baa1f5f
overture_version: 4
status: finished
held_reason: null
lon: -95.7180809
lat: 34.93233015
eave_height_m: 6.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003296
sculpt: sculpt.py
anchor:
  lon: -95.7180809
  lat: 34.93233015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000089c9c0a6f3ed57c09d96c4fe57774140c3031434f7ed57c08bb5094158774140b7f93548f7ed57c07be0be6955774140f4c13236f4ed57c05d3ddd2f557741402446cf2df4ed57c069e55e6056774140ad437fb2f3ed57c003aa24575677414089c9c0a6f3ed57c09d96c4fe57774140
  bbox:
  - -95.7182179
  - 34.9322872
  - -95.7179963
  - 34.9323808
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003296 — St. Joseph's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

St Joseph's Catholic Church, Krebs: red brick eclectic/Romanesque, central entrance tower/campanile with original 1886 bell, arcaded openings stacked three high on front, small wheel window, arched stained-glass windows flanking and along sides, steep gable roof, pyramidal tower cap with cross; photo front viewed.

## Match decision

Chosen GERS `875db3b9-99bb-4b08-b923-64506baa1f5f` v4, score 39.1, dist 0.9 m,
area 179.3 m², sources ['Microsoft ML Buildings']. score 39.1 dist 0.9m area 179.3, margin 13.6; 19.8x9.6m nave plan fits.
Anchor = footprint ring vertex-mean (-95.71808090, 34.93233015), never the NRHP point [-95.71822081499994, 34.932385185000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.32,7.51] v[-4.54,5.06] m on footprint axes
   (u at -2.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.5 m / total 15.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80003296 St. Joseph's Catholic Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: St Joseph's Catholic Church, Krebs: red brick eclectic/Romanesque, central entrance tower/campanile with original 1886 bell, arcaded openings stacked three high on front, small wheel window, arched stained-glass windows flanking and along sides, steep gable roof, pyramidal tower cap with cross; photo front viewed. Model: 1. Massing: footprint-rooted rect u[-12.32,7.51] v[-4.54,5.06] m on footprint axes (u at -2.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 39.1, dist 0.9 m, area 179.3 m², sources ['Microsoft ML Buildings']. score 39.1 dist 0.9m area 179.3, margin 13.6; 19.8x9.6m nave plan fits. Anchor = footprint ring vertex-mean (-95.71808090, 34.93233015), never the NRHP point [-95.71822081499994, 34.932385185000044]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
