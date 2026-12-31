---
nrhp_ref: '77000242'
name: Watson House
state: arkansas
county: ashley
city: Hamburg
address: 300 N. Cherry
gers_id: d1f2862c-d262-449d-8292-27eb9397f52c
overture_version: 2
status: finished
held_reason: null
lon: -91.79459383
lat: 33.22717788
eave_height_m: 7.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000242
sculpt: sculpt.py
anchor:
  lon: -91.79459383
  lat: 33.22717788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004ac3dfe5d8f256c0f44993f7169d40401878ee3ddcf256c0ee72b625179d4040dde9735adcf256c033d6485c119d404044d5f901d9f256c0ce6cfc2e119d40404ac3dfe5d8f256c0f44993f7169d4040
  bbox:
  - -91.7946993
  - 33.2270869
  - -91.7944884
  - 33.2272689
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 77000242 — Watson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1918 Neo-Classical Revival two-storey tan/buff brick house, essentially square plan, one-storey rear kitchen projection; two-storey verandah sheltering south and west street elevations, eight large Ionic columns rising full height to verandah roof, upper verandah railing with capped newel posts; symmetrical west entry facade, cast-stone lintels, double-hung windows (large lower sash, multi-pane/diamond upper), entry and upper verandah doors with sidelights/transoms; hipped main roof with two stuccoed gabled projections with semicircular fanlights over flat verandah roof; denticulated entablature/cornice. Now Ashley County Museum (candidate name matches). Section 7 read; photo pages viewed.

## Match decision

Chosen GERS `d1f2862c-d262-449d-8292-27eb9397f52c` v2, score 90.0, dist 0.0 m,
area 371.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, area 371.4 m2, candidate name 'Ashley County Museum' = Watson House museum use; 19.6x20.1 m square incl. verandah fits. Identity confident.
Anchor = footprint ring vertex-mean (-91.79459383, 33.22717788), never the NRHP point
(-91.79451388799998, 33.22713423500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 7.4 m / total 10.4 m from nomination form and
photo proportion. Palette wall [0.76, 0.62, 0.45, 1], roof [0.3, 0.29, 0.3, 1], accent [0.82, 0.78, 0.7, 1],
texture brick. Gaps/inference: Diamond upper sash/dentils simplified; verandah column count distributed 4+4 S/W; rear projection approximated east.

## Judge reviews

# Judge — 77000242 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: stuccoed gabled projections with semicircular fanlights over the verandah roof read as small dormers, and upper verandah railing/newel posts are weak
footprintProblem: none

Square two-storey buff-brick block, hipped roof, rear kitchen projection and two-storey south/west verandah with eight Ionic columns match nomination/photo and the named Ashley County Museum footprint. Diamond upper sash and dentils are simplified and openings are sparse in render. Regression/detail: regular symmetrical bays, verandah silhouette correct, dormer-like projections are the detail risk, no chimney/signage documented.
