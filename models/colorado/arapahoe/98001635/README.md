---
nrhp_ref: 98001635
name: Geneva Home
state: colorado
county: arapahoe
city: Littleton
address: 2305 W. Berry Ave.
gers_id: 899c1616-73f3-41f5-8395-2f4536f17704
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.01508821578948
lat: 39.6180649
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001635
sculpt: sculpt.py
anchor:
  lon: -105.01508821578948
  lat: 39.6180649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000DB8AFD65F7405AC0F57DDD8E15CF43401C4C7963F7405AC0735D424F14CF43402F75EB90F6405AC0C65B9D5214CF434058F49892F6405AC04820144A15CF43402F4A75A6F5405AC031DE454E15CF434035666DAEF5405AC0AC634B4519CF4340C3EFA65BF6405AC0ED24C74219CF43403A68C06AF6405AC0AE4A22FB20CF4340288705ADF6405AC0198B4BFA20CF4340645A9BC6F6405AC0A1CA7A7B21CF4340BD8BF7E3F6405AC0E3E71AC121CF434022F54311F7405AC0A787B20122CF43407033CB54F7405AC0712C393822CF43400A6BBEA5F7405AC066225B4C22CF43402E41A1F9F7405AC0F4AE303322CF4340AB48E06AF8405AC05A6034D021CF43403F4DD2A1F8405AC0AE1C10D720CF4340AABB0DC5F8405AC0195D39D620CF434057A6A9AFF8405AC0E340FE8815CF4340DB8AFD65F7405AC0F57DDD8E15CF4340
  bbox:
  - -105.0151837
  - 39.6178073
  - -105.0149933
  - 39.6182342
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001635 — Geneva Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1.5-story Craftsman coursed wood shingles glazed brick foundation, broad front gable vergeboards rafters brackets, gable porch, sunporches, rear wing, dormers, brick chimneys.

## Match decision

score37 dist3m; 578m2 oversize merged complex flagged.
Chosen GERS `899c1616-73f3-41f5-8395-2f4536f17704` v2, score 36.7, dist 3.3 m,
area 578 m², margin 17.8, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.254475116729736, name None, evidence ['dist 3.3m'].
Anchor = footprint ring vertex-mean (-105.01508821578948, 39.6180649), never the NRHP point [-105.01521785699998, 39.617886903000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 47.2×15.9 m block (u at -89.3°, front +v), gable_v roof, 1 story.
2. Openings/features: 5 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 7.0 m — Overture 5.25m mid; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 98001635 Geneva Home (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2/2.5/2/3.5/2 = 2.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: 1.5-story Craftsman house stretched into long merged block; gable porch, sunporches, vergeboards/brackets and dormers absent/token
footprintProblem: oversize-merged — 578m2 complex footprint
