---
nrhp_ref: '85001857'
name: House at 334--338 Walnut Street
state: arizona
county: santa_cruz
city: Nogales
address: 334--338 Walnut St.
gers_id: 580b82aa-bfc7-46f8-98dc-7142756d59f2
overture_version: 1
status: finished
held_reason: null
lon: -110.94412497
lat: 31.34005092
eave_height_m: 4.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001857
sculpt: sculpt.py
anchor:
  lon: -110.94412497
  lat: 31.34005092
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008d74ab8c6bbc5bc0e030d12005573f400b26fe286abc5bc0f504d37a09573f4022bb1cc06cbc5bc002a8983913573f40c89d2d7b6dbc5bc05dcbbff110573f400a3197546dbc5bc03394c95f10573f40e59c33fd6dbc5bc0ed1b4e4f0e573f408d74ab8c6bbc5bc0e030d12005573f40
  bbox:
  - -110.9442132
  - 31.339922
  - -110.9439795
  - 31.3401371
publishable: true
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

# 85001857 — House at 334--338 Walnut Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text inventory form + Photos PDF photo viewed. 1917-30 house at 334-338 Walnut, 1-story 70x30ft reinforced-concrete stucco Second Renaissance Revival, flat built-up roof, classical cornice, central recessed entry two wood doors on flanking walls, flat-roofed portico on 2 classical square columns, classical pilasters/cantons, 1/1 double-hung wood windows, original garage; photo shows raised terrace, portico right, pilastered side wall.

## Match decision

Chosen GERS `580b82aa-bfc7-46f8-98dc-7142756d59f2` v1, score 38.5, dist 1.5 m,
area 236.2 m², sources Google Open Buildings. Score38.5 dist1.5m area236.2m2 margin 2.4 over 22.6m2 fragment; block 21x10.9m close to documented 70x30ft, notch at SE corner excluded from modelled block.
Anchor = footprint ring vertex-mean (-110.94412497, 31.34005092), never the NRHP point
(-110.94408674999994, 31.339922410000042).

## Model / stages / palette / heights

1. Massing: stucco concrete block, flat roof/parapet.
2. Openings/features: recessed central entry, 1/1 windows front/side walls.
3. Refinement: portico on square columns, pilasters, classical cornice band, terrace steps.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-14.4,6.6] v[-5.5,5.4] m, u at 132.4°),
not on the full footprint bounding box. Heights eave 4.0 m / total 4.6 m:
Eave 4.0m one-story, parapet total 4.6m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001857 (independent, az2-0 Santa Cruz)

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: raised terrace and original garage are simplified/omitted and portico columns are plain square posts
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001857.png) and sculpt.py dimensions/openings; sculpt.py not edited.

21x10.9m flat-roof stucco block matches 70x30ft, recessed central entry, regular 1/1 windows, portico, pilasters, classical cornice and steps match form/photo. Second Renaissance detail is restrained rather than wrong. Detail check: windows/pilasters regular, no invented dormers or signage.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.
