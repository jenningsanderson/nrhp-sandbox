---
nrhp_ref: 11000730
name: Indian Stream Schoolhouse
state: new-hampshire
county: coos
city: Pittsburg
address: Tabor Rd.
gers_id: 67249237-8e5c-4ef2-b4ad-4a512ac26838
overture_version: 1
status: finished
lon: -71.4443617
lat: 45.0465503
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000730.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000730.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000730
sculpt: sculpt.py
anchor:
  lon: -71.4443617
  lat: 45.0465503
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f00dcf5c71dc51c07775d88ef38546400f5e60fb6edc51c05f47776bf48546406e1ee27a6fdc51c093686e2af78546404fce50dc71dc51c0ac96cf4df6854640f00dcf5c71dc51c07775d88ef3854640
  bbox:
  - -71.4444495
  - 45.0464953
  - -71.4442738
  - 45.0466054
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000730 — Indian Stream Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1-1/2 story front-gable 3x4 bay wood-frame, faces east to Tabor Rd deeply set back, concrete foundation, asphalt roof, brick corbeled chimney near rear west end, square clapboard belfry with hipped roof at front east end, butt clapboards, 2/2 sash, double entry doors center front with window each side and two in gable peak, three windows each side, rear west shed addition. Text+embedded photos (Photos PDF is placeholder PNG; photo log in text).

## Match decision

assumptive identity_held: REJECTED top 118ace56 point-in-footprint score90 (unnamed 90.2m2) in favour of 67249237 exact OSM name 'Indian Stream Schoolhouse', class school, 1 floor, score41.1 dist23.9m, 9.6x11.8m matching 3x4-bay plan; third similar rectangle a7ad9cde west also rejected as unnamed. Chosen GERS `67249237-8e5c-4ef2-b4ad-4a512ac26838` v1, score 41.1,
dist 23.9 m, area 115.4 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.4443617, 45.0465503), never the NRHP point
(-71.44422191699994, 45.04630840000004).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 14°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

Heights eave 4.2 m / total 7.2 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 11000730 Indian Stream Schoolhouse
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Model sits ~1.7m short of the footprint's east/front edge; shift/stretch main block to the named footprint.
footprintProblem: unsure-match

Exact-name OSM candidate was rightly preferred over the unnamed point-in-footprint rectangle; 9.6x11.8m scale fits the 3x4-bay plan, identity plausible but still assumptive.
Front-gable 1.5-story massing, square hipped belfry at the front ridge, rear shed and corbeled chimney position match Section 7.
Double entry flanked by windows, two gable windows and three side windows each side are all present and regular.
White clapboard/dark asphalt palette is right; flagpole post is an undocumented minor addition.
