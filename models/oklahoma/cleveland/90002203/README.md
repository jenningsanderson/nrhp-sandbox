---
nrhp_ref: '90002203'
name: Santa Fe Depot
state: oklahoma
county: cleveland
city: Norman
address: Jct.of Abner Norman Dr. and Comanche St.
gers_id: 9cb35539-63db-4d2f-8a18-4cfc9b9efb41
overture_version: 1
status: finished
held_reason: null
lon: -97.44289639
lat: 35.21990943
eave_height_m: 4.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90002203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90002203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90002203
sculpt: sculpt.py
anchor:
  lon: -97.44289639
  lat: 35.21990943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a9554f41595c58c067c17a922a9c41405599733a5a5c58c09d64abcb299c4140d87a2bb7595c58c08cfff114289c41401fcbcc165a5c58c0a4e59bc8279c41403e5dddb1585c58c0e8b8bf1f239c41401454f943585c58c05f8dfd76239c414038a34165575c58c0aec0eb8e209c4140e64b5e53565c58c06c13dd69219c41408c5c8132575c58c0475f9c53249c41406e8b8dd4565c58c005fa449e249c4140af18bf3a585c58c015257c4a299c41408b5649bf585c58c0d3d9c9e0289c4140a9554f41595c58c067c17a922a9c4140
  bbox:
  - -97.4430071
  - 35.2197436
  - -97.4427689
  - 35.2200492
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 90002203 — Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Santa Fe Depot Norman 1909: one-story brick Mission Revival, cross-gabled flat clay tile roof metal ridge, straight-edge false fronts Santa Fe logo discs, projecting east entry portal, arched telegraph window west, porte-cochere semi-elliptical arches stepped parapet, baggage wing double doors diamond panes, limestone beltcourse/keystones, brick end chimney. Photos viewed.

## Match decision

Chosen GERS `9cb35539-63db-4d2f-8a18-4cfc9b9efb41` v1, score 39.4, dist 0.6 m,
area 312.7 m², sources OpenStreetMap. Score 39.4 dist 0.6m margin 39.4, 313m2 named Norman Amtrak. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44289639, 35.21990943), never the NRHP point
(-97.44283754499997, 35.21994313600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.9×11.5 m frame on footprint axes (u at -63.8°),
   roof/tower massing per nomination (gable_u).
2. Openings/features: 7-bay front / 4-bay sides, 1 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 4.8 m / total 7.2 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 90002203 Santa Fe Depot
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Santa Fe Depot Norman 1909: one-story brick Mission Revival, cross-gabled flat clay tile roof metal ridge, straight-edge false fronts Santa Fe logo discs, projecting east entry portal, arched telegraph window west, porte-cochere semi-elliptical arches stepped parapet, baggage wing double doors diamond panes, limestone beltcourse/keystones, brick end chimney. Photos viewed. Model: 1. Massing: footprint-rooted 34.9×11.5 m frame on footprint axes (u at -63.8°), roof/tower massing per nomination (gable_u). 2. Openings/features: 7-bay front / 4-bay sides, 1 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as Match: score 39.4, dist 0.6 m, area 312.7 m², sources OpenStreetMap. Score 39.4 dist 0.6m margin 39.4, 313m2 named Norman Amtrak. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44289639, 35.21990943), never the NRHP point (-97.44283754499997, 35.21994313600004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
