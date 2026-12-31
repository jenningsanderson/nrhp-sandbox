---
nrhp_ref: '90001381'
name: Rosenwald School
state: arkansas
county: pike
city: Delight
address: AR 26
gers_id: f8cd92b2-2728-4ade-9cc4-22693cbbd00e
overture_version: 4
status: finished
held_reason: null
lon: -93.454848225
lat: 34.03707845
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001381
sculpt: sculpt.py
anchor:
  lon: -93.454848225
  lat: 34.03707845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009f28bffb195d57c02d7cd866be0441403472cc681a5d57c068d0d03fc1044140a909ec7b1e5d57c0bca65192bf0441404a60730e1e5d57c0825259b9bc0441409f28bffb195d57c02d7cd866be044140
  bbox:
  - -93.4549856
  - 34.0370094
  - -93.4547109
  - 34.0371475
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

# 90001381 — Rosenwald School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

c.1938 WPA Rosenwald School, one-story frame novelty siding, cast-concrete foundation, rectangular gable-roof building composition shingles, south front half-porch gable roof concrete steps/floor four wood columns, north eight 9/9 double-hung windows + two smaller stage windows east, south symmetrical two small + two large nine-pane stationary windows, east stage/restroom end with two doors (photos), c.1943 cafeteria west not modelled. Section 7 read, photos viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `f8cd92b2-2728-4ade-9cc4-22693cbbd00e` v4, score 39.5, dist 0.5 m,
area 233.9 m², sources Microsoft ML Buildings.
score 39.5, dist 0.5m, area 233.9m2, margin 16.7 over Harrison Church 641.9m2 at 17.2m (rejected: church, too large); 24.4x11.9m skewed outline fits long school + east restroom projection. Identity confident.
Anchor = footprint ring vertex-mean (-93.454848225, 34.03707845), never the NRHP point
(-93.45484250399994, 34.03713079800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 9°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 3.6 m / total 6.2 m from nomination form and photo proportion.
Palette wall [0.9, 0.88, 0.82, 1], roof [0.35, 0.33, 0.3, 1], accent [0.5, 0.46, 0.4, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 90001381 Rosenwald School (arkansas/pike)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: north eight 9/9 windows plus two stage windows read as fewer, irregular triangular openings
footprintProblem: none

Long one-storey frame school, gable roof, south half-porch on four columns with steps, east stage/restroom end with doors and white novelty siding match photos; footprint fits long school plus east projection, church candidate correctly rejected. Window count/shape on the long elevation is the main loss; cafeteria correctly omitted.

Regression/detail: openings should be regular nine-pane rhythm — model shapes are irregular in render; porch/gable silhouette correct, small chimney present, no signage invented.
