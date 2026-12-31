---
nrhp_ref: '93001253'
name: Madison County Courthouse
state: arkansas
county: madison
city: Huntsville
address: 1 Main St.
gers_id: 933ff5c1-40fe-4299-95fd-eadc7b1d16f8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.73656935
lat: 36.08706923
eave_height_m: 10.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001253
sculpt: sculpt.py
anchor:
  lon: -93.73656935
  lat: 36.08706923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ef7ecb52216f57c00f4e9f78290b4240a58c13ba266f57c0569e40d8290b42406310b3f2266f57c0e990e56e210b42406bf3ffaa236f57c0cbed0335210b424017de9b95236f57c0599c7b59240b4240244d7276216f57c02fefbb33240b4240ef7ecb52216f57c00f4e9f78290b4240
  bbox:
  - -93.7367522
  - 36.0869509
  - -93.7364089
  - 36.0872145
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001253 — Madison County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1939-42 Art Deco courthouse, three stories + full basement (summary says four), glazed brick, limestone watertable/belt course/coping, flat roof, rectangular plan + one-story south addition/jail, north front central recessed 3 glass/wood doors in limestone surround, MADISON COUNTY COURT HOUSE inscription over seven two-story metal casements, 10 street casements, east/west 7 windows upper floors. Frame u=west, front north=-v. Section 7 read; text-led.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

933ff5c1 score 57.7, dist 7.3m, name-sim 1.00 'Madison County Courthouse', 719.5m2, 29.7x28.4m. Identity confident.
Chosen GERS `933ff5c1-40fe-4299-95fd-eadc7b1d16f8` v2, score 57.7, dist 7.3 m, area 719.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-93.73656935, 36.08706923), never the NRHP point (-93.73649220799996, 36.08727184800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.7×28.4 m frame (u at 177.6°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 10.8 m / total 11.5 m from story count and text/photo proportion.
Palette wall [0.62, 0.45, 0.34, 1] roof [0.34, 0.34, 0.35, 1] accent [0.84, 0.8, 0.72, 1], texture glazed brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — madison/93001253

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: north front modelled with five two-story casements where Section 7 documents seven two-story metal casements under the MADISON COUNTY COURT HOUSE inscription (lettering itself absent, blank band)
footprintProblem: none

Three-story glazed-brick block, flat roof, limestone belt/watertable bands, central recessed triple doors, one-story south addition/jail and regular casement rhythm match Section 7; identity confident by name (score 57.7). Roof slab is cream trim colour rather than asphalt, east/west upper floors modelled as seven windows each against documented east 7 / west 5+1, and south chimney placement is approximate. Windows regular; no regression.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
