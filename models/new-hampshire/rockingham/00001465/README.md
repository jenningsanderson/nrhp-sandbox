---
nrhp_ref: 821
name: Danville Town House
state: new-hampshire
county: rockingham
city: Danville
address: 210 Main St., NH 111A
gers_id: 86865271-ab77-4cc4-affa-6e9cc9c344b2
overture_version: 2
status: finished
lon: -71.12270989999999
lat: 42.91528993
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001465
sculpt: sculpt.py
anchor:
  lon: -71.12270989999999
  lat: 42.91528993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006b1789bfdcc751c056421c9029754540184740e0dcc751c0399105f1267545408aeeb490dbc751c0ce22cacd267545405a6a1899dbc751c0c937802326754540a98999d8d7c751c09929adbf25754540b57c6eb2d7c751c02ddd13da287545402c7fbe2dd8c751c0e516a9e628754540fde31824d8c751c0af7378ad29754540f5cf1d0edcc751c0c73f7d152a754540308caa15dcc751c0208b7e7e297545406b1789bfdcc751c056421c9029754540
  bbox:
  - -71.1228562
  - 42.9152145
  - -71.1225401
  - 42.9153468
publishable: true
held_reason: null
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001465 — Danville Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1886 Danville Town Hall, gable-front west to Main St: 2-story main block, 1-story projecting front pavilion, shallow rear addition, granite foundation, clapboard/vinyl imitation, steep asphalt gables with shallow parapets, paired brick interior-end chimneys at front gable, weathervane (original ventilator removed 1930s), open hipped porch across pavilion front on square posts, double doors north half of pavilion front, 3-part colored-glass window above porch, sign, louvered peak opening, main sides 4 evenly spaced 1/1 windows each level (upper with colored transoms), rear addition 10ft deep. Photos 1-2 viewed.

## Match decision

Identity: confident. Top candidate 86865271 score53.2 dist7.1m area299.6 name 'Danville Town Hall' - confident. Rejected 814dde6c 500m2 rectangle south (other municipal building), 873a536b Danville Baptist Church 128m north.
Chosen GERS `86865271-ab77-4cc4-affa-6e9cc9c344b2` v2, score 53.2, dist 7.1 m,
area 299.6 m². Anchor = footprint ring vertex-mean
(-71.12270989999999, 42.91528993), never the NRHP point (-71.12289471199995, 42.91519332000007).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at -4°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 7.2/total 11.2m from 2-story form + steep gable in photos; Overture height 5.39 not used as ridge. Unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 00001465 Danville Town House
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Porch is a flat slab, not the documented open hipped porch; add hip, sign and gable parapets.
footprintProblem: none
Massing reads correctly: 2-story gable-front main block, 1-story front pavilion and shallow rear addition within the 299.6 m2 footprint.
Side elevations carry the documented 4-bay rhythm on both levels and the pavilion door is offset north with the wide colored-glass window above.
Paired brick chimneys at the front gable and weathervane post are present; granite foundation band is shown.
Defects are detail-level: slab porch roof, missing sign/parapets, and plain window glass where colored transoms are documented.
