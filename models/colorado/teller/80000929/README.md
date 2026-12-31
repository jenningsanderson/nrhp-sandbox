---
nrhp_ref: 80000929
name: Victor Hotel
state: colorado
county: teller
city: Victor
address: 4th St. and Victor Ave.
gers_id: edc4a57a-a916-4746-b086-8ded0fa6afac
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.1411228
lat: 38.710454325
eave_height_m: 13.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000929
sculpt: sculpt.py
anchor:
  lon: -105.1411228
  lat: 38.710454325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cc29013109495ac08309ede6f35a4340cb2665f709495ac0215c5c3eed5a43405c32d81e07495ac01c430070ec5a43405c35745806495ac0bfb10c16f35a4340cc29013109495ac08309ede6f35a4340
  bbox:
  - -105.1412333
  - 38.7103405
  - -105.1410123
  - 38.7105683
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 1.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000929 — Victor Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Four-story load-bearing brick hotel basement, west main facade five bays south three bays single/paired windows, flat roof four chimneys east/north walls, tan hard-burned brick west/south sand brick north/east stretcher bond arched entrances/windows rounded sills, SW recessed corner entrance brick arches, roof extends 3ft boxed cornice frieze brackets, first large square windows second/third paired 1/1 rectangular fourth paired broken-arch. Photo 1 viewed corner hotel sign, arched top floor, bracket cornice.

## Match decision

Chosen GERS `edc4a57a-a916-4746-b086-8ded0fa6afac` v1, score 90.0, dist 0.0 m,
area 352 m², sources OpenStreetMap. score90 point-in dist0 margin57.9; footprint 22.8x15.3m.
Anchor = footprint ring vertex-mean (-105.1411228, 38.710454325), never the NRHP point
(-105.14108366399995, 38.71045975700008).

## Model / stages / palette / heights

1 four-story flat-roof brick block; 2 five-bay west/three-bay south windows all floors storefronts; 3 boxed cornice brackets chimneys corner recess approx door. Palette tan brick.

Heights eave 13.6 m / total 14.6 m: Eave 13.6/total 14.6m four stories photo.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 80000929 Victor Hotel (teller, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/1/2/3.5/4 = 2.70
Verdict: HELD
Largest discrepancy: Five-bay west/three-bay south paired windows, arched top floor, storefronts and recessed corner entrance in photo are almost entirely absent; render is a blank four-story box with a corner column of windows.
footprintProblem: none

Footprint point-in good. Tan brick palette correct, boxed cornice only sticks. Major openings fix needed.
