---
nrhp_ref: '84001714'
name: Flanders' Block
state: minnesota
county: watonwan
city: Madelia
address: 30 W. Main St.
gers_id: babe2146-b806-4194-8bca-103b7a097775
gers_ids:
- babe2146-b806-4194-8bca-103b7a097775
overture_version: 2
status: finished
held_reason: null
lon: -94.4178591
lat: 44.05056099
eave_height_m: 8.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001714
sculpt: sculpt.py
anchor:
  lon: -94.4178591
  lat: 44.05056099
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001000000036c41d14b99a57c01979b4cc7d0646403dc1b45ec29a57c07e86dcb17d064640cc649357c29a57c01ca501727806464068b9c72dc19a57c06fa35c757806464073daae2bc19a57c03af2f6d676064640083e61e4c09a57c0406daf6076064640808ea042bf9a57c0bdeab76576064640694cd246bf9a57c063dbfd8579064640abfc7ca5bd9a57c04b992f8a79064640ecbdf8a2bd9a57c0990e9d9e770646400a4d6d04bd9a57c0c38d4aa077064640bd6a0a09bd9a57c0506ad4e87a064640dce51192bb9a57c0382806ed7a0646406a89f08abb9a57c047ba55c675064640dda9ca08b99a57c08276e2cd7506464036c41d14b99a57c01979b4cc7d064640
  bbox:
  - -94.4181134
  - 44.0504692
  - -94.4175436
  - 44.0507141
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001714 — Flanders' Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1872 two-story cream-brick commercial block, patterned brick cornice, eight arched double-hung second-level windows inset in secondary arches on north front, 1915 street level five archways in eastern five bays + conventional storefront in western three bays (later sheathing). Photo: north elevation viewed, flat parapet roof.

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0m, area 910.2m2, margin 84.7. 45.4m north front = 8 bays; stepped south rear in footprint modelled as polygon prism.
Anchor = footprint ring vertex-mean (-94.41785910, 44.05056099), never the NRHP point [-94.41782057599994, 44.05061881700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.6x27.1 m frame (u at 0°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 8.2 m / total 8.8 m from story count, nomination dimensions and photo proportion.
Palette wall [0.82, 0.74, 0.58, 1] roof [0.32, 0.3, 0.3, 1] accent [0.25, 0.23, 0.22, 1] texture brick, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84001714 Flanders' Block

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.5/4.0/3.0/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: stepped rear footprint is extruded full-height and side-elevation arched windows are inferred, neither documented in Section 7/photos
footprintProblem: none

Massing/roof: two-story flat-parapet commercial block on the point-in-footprint polygon, 45 m north front, matches photo. Openings/bays: eight arched second-level windows and the 1915 street level — three western storefront bays plus five eastern archways — are correctly counted, ordered and regularly spaced. Features: cornice/storefront bands and bay piers present, but patterned-brick cornice and secondary arches around the upper windows are simplified to plain trim/piers. Materials/color: cream brick with dark storefront accent is correct. Footprint fit: score-90 point-in-footprint match, front length consistent with eight bays.

Regression/detail check: Stage-3 bands/piers preserve the regular eight-bay rhythm; no complexity without evidence on the principal facade, no dormers/chimneys/signage invented in the silhouette.
