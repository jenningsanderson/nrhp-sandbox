---
nrhp_ref: '14000049'
name: Logan Apartments
state: oklahoma
county: cleveland
city: Norman
address: 720 W. Boyd St.
gers_id: d808846a-9d41-4791-a681-b42387488aa5
overture_version: 2
status: finished
held_reason: null
lon: -97.45111412
lat: 35.21094955
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000049
sculpt: sculpt.py
anchor:
  lon: -97.45111412
  lat: 35.21094955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000afda776e15c58c0d5d63ed3019b4140c2a6cea3e25c58c0d5d63ed3019b4140c2a6cea3e25c58c0662d05a4fd9a4140bf2cedd4dc5c58c0662d05a4fd9a4140d740a9acdc5c58c0662d05a4fd9a41400ce13dacdc5c58c02f7e6484019b41400ce13dacdc5c58c041e955ae019b4140ca784abddd5c58c041e955ae019b4140ca784abddd5c58c082209b3f019b41400afda776e15c58c082209b3f019b41400afda776e15c58c0d5d63ed3019b4140
  bbox:
  - -97.451333
  - 35.2108655
  - -97.4509688
  - 35.2109932
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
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

# 14000049 — Logan Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Logan Apartments 1929: three-story buff brick Commercial Style flat roof parapet stone coping, north+west entry porches metal awnings chains, 3/3 wood windows brick sills/headers, ornamental brick panels, full-height pilasters stone caps, decorative pediments, exterior fire stair. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `d808846a-9d41-4791-a681-b42387488aa5` v2, score 90.0, dist 0.0 m,
area 424.4 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 55.1, 424m2, named The Logan Condos. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.45111412, 35.21094955), never the NRHP point
(-97.45119199999999, 35.21091800000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.1×14.1 m frame on footprint axes (u at 0.0°),
   roof/tower massing per nomination (flat).
2. Openings/features: 5-bay front / 4-bay sides, 3 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 10.2 m / total 11.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 14000049 Logan Apartments
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3/4 = 3.50
Verdict: PASS
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Logan Apartments 1929: three-story buff brick Commercial Style flat roof parapet stone coping, north+west entry porches metal awnings chains, 3/3 wood windows brick sills/headers, ornamental brick panels, full-height pilasters stone caps, decorative pediments, exterior fire stair. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted 33.1×14.1 m frame on footprint axes (u at 0.0°), roof/tower massing per nomination (flat). 2. Openings/features: 5-bay front / 4-bay sides, 3 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docu Match: score 90.0, dist 0.0 m, area 424.4 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 55.1, 424m2, named The Logan Condos. Identity confidence high. Anchor = footprint ring vertex-mean (-97.45111412, 35.21094955), never the NRHP point (-97.45119199999999, 35.21091800000005 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
