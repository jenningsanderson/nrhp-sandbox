---
nrhp_ref: 79000196
name: Holy Resurrection Orthodox Church
state: new-hampshire
county: coos
city: Berlin
address: Petrograd St.
gers_id: 87601cfc-e29e-4caa-890b-c05b4f8154fe
overture_version: 5
status: finished
lon: -71.1911477
lat: 44.4681134
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000196
sculpt: sculpt.py
anchor:
  lon: -71.1911477
  lat: 44.4681134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dac534d33dcc51c0337f96f8ed3b464087c43d963ecc51c07cf54c8aea3b464082f9d0aa3bcc51c02f5e3d38e93b4640593508733bcc51c005210f33ea3b46403b95c2723acc51c0cada4bbfe93b4640a15dcf213acc51c046240a2deb3b46400be0771d3bcc51c058eb1f9feb3b4640ee3c96e33acc51c028a902a4ec3b4640dac534d33dcc51c0337f96f8ed3b4640
  bbox:
  - -71.19132
  - 44.4680548
  - -71.1910481
  - 44.4681998
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000196 — Holy Resurrection Orthodox Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Two-story woodframe on granite foundation, 36x63ft excluding entrance/stair, white clapboards/trim, green asphalt gable-on-hip roof, polygonal convex altar roof rear, six gold metal onion domes with gold crosses plus two roof crosses, projecting gabled portico/belfry front with triptych arched windows, four entrance doors, wide exterior stair parallel to wall, side windows small/regular/triple/small. Photos 1+3 viewed (southwest side, side+front southeast).

## Match decision

confident: score55.2 margin, dist9.8m, exact name match, 209m2 vs 36x63ft=211m2 nomination dimensions. Chosen GERS `87601cfc-e29e-4caa-890b-c05b4f8154fe` v5, score 55.2,
dist 9.8 m, area 209.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.1911477, 44.4681134), never the NRHP point
(-71.19127468099998, 44.46828809300007).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -18°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

Heights eave 7.4 m / total 11.0 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 79000196 Holy Resurrection Orthodox Church
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Granite foundation band is rendered gold (accent material); recolour it granite and give domes an onion profile.
footprintProblem: none

Exact-name match and 209m2 vs 36x63ft nomination dims make identity/footprint strong.
Gable-on-hip green roof, polygonal altar end, projecting portico/belfry and exterior stair match photos.
Six gold domes with crosses are present but conical, not onion-shaped; side small/triple/small window rhythm is captured.
White clapboard/green roof/gold palette is right except the gold foundation band, a clear material error.
