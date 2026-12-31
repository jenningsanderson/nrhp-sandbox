---
nrhp_ref: 85000478
name: Holderness Free Library
state: new-hampshire
county: grafton
city: Holderness
address: Junction of US 3 and NH 113
gers_id: ab158f59-e9fa-4fe3-ac15-a155be75e97c
overture_version: 1
status: finished
held_reason: null
lon: -71.5875106375
lat: 43.731395275
eave_height_m: 4.3
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000478
sculpt: sculpt.py
anchor:
  lon: -71.5875106375
  lat: 43.731395275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f4bcc05197e551c0cc947b26a0dd454016c9b2bb9be551c0665309aaa1dd45402df1db6b9ce551c0f7a9cf7a9ddd4540931ee10f9ae551c0f19073ac9cdd4540b1097ab999e551c079ca6aba9edd454070d5d06199e551c08bd9379c9edd45406a15fda199e551c09e1c4f159ddd454059b043eb97e551c0f767507e9cdd4540f4bcc05197e551c0cc947b26a0dd4540
  bbox:
  - -71.5876722
  - 43.7313383
  - -71.5873608
  - 43.7314961
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: f02b1aae-c546-4ccd-aca2-5963ea2f68d9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000478 — Holderness Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity confident by exact name; NRHP point offset 67m; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

One-story brick hip-roof library, long south side to Route 3, basement exposed rear; granite foundation/watertable, common-bond brick, quoins, projecting band above windows, brick crosses, bracketed flared eaves, slate hip with copper ridges, large north-slope chimney; 3-bay south front, central enclosed wooden porch (convex metal roof, fluted pillars, segmental pediment, sign panel), triple windows in side bays and east/west ends, rear recess/future door + chimney west of it. Photo 1 (west+south) viewed.

## Match decision

Chosen GERS `ab158f59-e9fa-4fe3-ac15-a155be75e97c` v1, score 25.0, dist 67.2 m,
area 295.1 m², sources OpenStreetMap. Confident by exact name 'Holderness Free Library' (name-sim 1.00) at US3/NH113 junction despite NRHP point 67.2m NE (score 25.0); 295.1m2 OSM outline with south porch notch matches plan; post-office candidate 173m rejected by name.
Anchor = footprint ring vertex-mean (-71.5875106375, 43.731395275), never the NRHP point
(-71.58775118799997, 43.73209730600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -13.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.3 m / total 7.1 m. Eave 4.3m/hip ridge 7.1m from one-story form + Photo 1 proportion.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 85000478 Holderness Free Library
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Quoins are dark full-height corner boxes; make them light stone quoins and open the enclosed porch detail.
footprintProblem: none
One-story brick hip-roof library with central porch and triple windows matches plan/photo description.
Three-bay south front and triple side/end windows are correctly counted.
Bracketed eaves and chimney are present; dark accent band/quoins misstate granite/stone trim.
Exact-name footprint at the junction resolves the offset NRHP point.
