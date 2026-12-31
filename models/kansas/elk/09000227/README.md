---
nrhp_ref: 09000227
name: Elk County Courthouse
state: kansas
county: elk
city: Howard
address: 127 N. Pine
gers_id: 3d99837d-aa23-4c55-b1a1-71a17f8438f8
overture_version: 4
status: finished
held_reason: null
lon: -96.26163526
lat: 37.4695317
eave_height_m: 10.5
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000227
sculpt: sculpt.py
anchor:
  lon: -96.26163526
  lat: 37.4695317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f748394ec01058c01f1730dc14bc42402308a1cdbb1058c0fb9c71d014bc4240538c3dc5bb1058c05d8c81751cbc42403a47d38fbc1058c01bcb05781cbc4240a587fc8ebc1058c0cdb7f41e1dbc4240cecc2786bf1058c09e3358271dbc4240f74bd587bf1058c0ab155c621bbc424044fd8925c01058c0d49409641bbc4240cd9b7928c01058c023f609a018bc42400f8b074ac01058c023f609a018bc4240f748394ec01058c01f1730dc14bc4240
  bbox:
  - -96.2617374
  - 37.4693852
  - -96.2614606
  - 37.4696397
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 09000227 — Elk County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1907 two-story+raised basement buff brick/red mortar, limestone basement/belt/sills/lintels, 89x74ft, main hipped red clay tile roof + intersecting N/S hips, 3 flat sections red standing seam, W front central clock tower rising 40ft, round-arch W entrance+glass vestibule, paired 1/1 in raised brick arch above, 4-face clock lower tower, round-arch belfry openings upper, 1-story flat bays flanking W corners, W 4 round-arch 2nd/6 1st windows, N/S symmetrical 3-bay central round-arch entrances, 4+4 windows, small central hipped dormers, E 3 pairs/floor. Photos not digitized, text only.

## Match decision

Chosen GERS `3d99837d-aa23-4c55-b1a1-71a17f8438f8` v4, score 90.0, dist 0.0 m,
area 643.6 m², sources Microsoft ML Buildings. score90 point-in-footprint margin70.1 area643.6m2 vs 89x74ft=611m2, 24.5x28.1m bbox fits. Sheriff/jail neighbour explicitly rejected (named, 20.1m).
Anchor = footprint ring vertex-mean (-96.26163526, 37.4695317), never the NRHP point [-96.26160653599999, 37.46938919200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×28.1 m bbox on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/turret/steps/sign bands as documented;
   lettering not modelled.

Heights eave 10.5 m / total 21.0 m from nomination form and
photo proportion (see sculpt.py). Gaps/inference flagged in match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (KSHS where NPS not digitized) were sufficient.

## Judge reviews

# Independent judge — 09000227

Scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: clock tower is too short (pyramid top ~18.6m vs documented tower rising 40ft above building/total 21m) and clock/belfry openings are modelled on only two faces, not four
footprintProblem: none

Evidence: Section 7 text only, photos not digitized (cache-ks2-6), vs candidate render.
Massing/roof 3: two-story+raised basement block, main red hipped tile roof, intersecting N/S hips, 1-story flat W corner bays and W central tower all present; intersecting hips read as small bumps and tower height is understated.
Openings/bays 4: documented counts followed - W round-arch entrance, paired arch above, 4 arched upper/6 lower W, N/S symmetrical central arched entrances with 4+4 windows, E three pairs per floor; regular bay rhythm, no overlap regression.
Features 3: clock discs/belfry arches, limestone basement/belt, N/S hipped dormers and steps present, but clock/belfry only on W/E tower faces and dormers are token-sized. No signage/chimneys documented.
Materials/color 4: buff brick walls, red clay tile/standing-seam roofs, limestone trim match text.
Footprint fit 4: score90 point-in-footprint, 643.6m2 vs 89x74ft=611m2, bbox fits; sheriff/jail neighbour rejected.
Regression/detail: tower finial is a plain spike, acceptable; four-face clock detail is the shortfall.
