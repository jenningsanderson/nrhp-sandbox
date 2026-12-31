---
nrhp_ref: 82001677
name: Old Grafton County Courthouse
state: new-hampshire
county: grafton
city: Plymouth
address: 1 Court St.
gers_id: 36f20b7a-2baf-4ce3-ad72-ab76fad26d2e
overture_version: 1
status: finished
held_reason: null
lon: -71.6887115
lat: 43.7582988
eave_height_m: 3.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001677
sculpt: sculpt.py
anchor:
  lon: -71.6887115
  lat: 43.7582988
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009de227c412ec51c086d4a35f11e14540fb8568be14ec51c0b5b4649f11e14540e98da4ee14ec51c010c41e7f0ee145408bea63f412ec51c0e1e35d3f0ee145409de227c412ec51c086d4a35f11e14540
  bbox:
  - -71.6887776
  - 43.7582473
  - -71.6886454
  - 43.7583503
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001677 — Old Grafton County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1774 one-story hip-roofed frame courthouse, square 34ft plan, brick/stone foundation, clapboard, wide corner boards, deep soffit/cyma crown, three-bay north front and east, central north doorway with gable porch on diagonal braces, 12/12 windows, square open cupola low hip on four columns, west-wall chimney flanked by windows, 8x12ft rear addition. Photo 1 viewed.

## Match decision

REJECTED top 9824b6f6 Plymouth Town Hall 443m2 and 53dddbd4 674m2 - far larger than 34ft square. Reassigned 36f20b7a v1 score26.6 dist13.4m area103.2, 9.7x10.6m exact size convergence.
Identity: confident by size: 34x34ft square =103m2 candidate; top candidates rejected.
Anchor = footprint ring vertex-mean (-71.6887115, 43.7582988), never the NRHP point [-71.68864553799995, 43.75812668900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 175.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 3.7 m / total 7.4 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82001677 Old Grafton County Courthouse
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Minor: cupola cap is pyramidal rather than low hip; west chimney/windows could flank more clearly.
footprintProblem: none
Square one-story hip-roof courthouse, open cupola on columns and rear addition match photo.
Three-bay north/east fronts, central door and 12/12 sash with shutters are correct.
Gable entry porch on posts, corner boards, deep cornice band and west chimney are present.
Footprint area exactly converges on 34x34ft square after rejecting larger neighbours.
