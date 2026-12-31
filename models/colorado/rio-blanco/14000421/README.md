---
nrhp_ref: '14000421'
name: Coal Creek School
state: colorado
county: rio-blanco
city: Meeker
address: 617 Cty. Rd. 6
gers_id: 96bb6b24-bba5-45a0-aecb-a5b25bf498af
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.817374
lat: 40.0312415
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000421
sculpt: sculpt.py
anchor:
  lon: -107.817374
  lat: 40.0312415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d2c8e7154ff45ac0e1b20a9b0104444012842ba050f45ac0e1b20a9b0104444012842ba050f45ac049145ad6fd034440d2c8e7154ff45ac049145ad6fd034440d2c8e7154ff45ac0e1b20a9b01044440
  bbox:
  - -107.817421
  - 40.031184
  - -107.817327
  - 40.031299
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000421 — Coal Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos(in text).

## Evidence

Single-story rectangular 23x39ft stone foundation, locally quarried sandstone largely stucco-covered patches; steep gable metal roof (orig wood shingle), brick chimney at peak north; south front two doors transoms, arched window between extending into gable (1/1 with colored-glass small lights, missing), decorative ledge/brackets, south gable decorative scallop/diamond wood shingles; east/west identical three double-hung each; north two 2/2, clapboard gable. Privy/horse shed not modelled. Photos in Text PDF.

## Match decision

Chosen GERS `96bb6b24-bba5-45a0-aecb-a5b25bf498af` v1, score 39.5, dist 0.5 m,
area 102.5 m², sources OpenStreetMap. score39.5 dist0.5m area102m2 12.7x8.0m vs text 11.9x7.0m margin30.1.
Anchor = footprint ring vertex-mean (-107.817374, 40.0312415), never the NRHP point
(-107.81732094899996, 40.031257905000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.9×7.0 m block on footprint axes (u at 90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 3.7 m / total 6.4 m from nomination form and photo proportion.
Wall [0.76, 0.7, 0.6, 1] roof [0.48, 0.44, 0.4, 1] accent [0.9, 0.87, 0.8, 1] texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 14000421 Coal Creek School (rio-blanco, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/2/2/3.5/4 = 2.80
Verdict: HELD
Largest discrepancy: Steep gable roof planes overshoot/garble and south front two doors with arched gable window, scallop/diamond shingles and three-window sides are sparse/absent in render.
footprintProblem: none

Photos PDF not digitized; judged vs Section 7. Footprint size close to 23x39ft. Stucco/sandstone palette plausible. Fix roof and front composition.
