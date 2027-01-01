---
nrhp_ref: 92001409
name: Hayden Depot
state: colorado
county: routt
city: Hayden
address: 300 W. Pearl St.
gers_id: bac1fe32-5420-4cad-91c9-5a627d820c22
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.26075395
lat: 40.49640875
eave_height_m: 6.7
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001409
sculpt: sculpt.py
anchor:
  lon: -107.26075395
  lat: 40.49640875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008946D2C9ADD05AC0EEAE58688C3F4440CE9BD4E1B2D05AC0E839D8518B3F44403980D998B2D05AC0D2037A3C883F4440F52AD780ADD05AC0D878FA52893F44408946D2C9ADD05AC0EEAE58688C3F4440
  bbox:
  - -107.2609181
  - 40.4963451
  - -107.2605898
  - 40.4964724
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001409 — Hayden Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1918 depot 83x26ft rectangular, concrete foundation/basement, brick superstructure/chimney, terra cotta tile hip roof wide eaves, main two stories baggage/freight one-story east wing, rectangular bays both sides, sliding baggage doors, south loading dock, large wood sash windows.

## Match decision

score53.1 dist0.1m name-sim Hayden Heritage Center margin52.7; 281m2/26.6x10.5m vs documented 200m2 25.3x7.9m — bays/dock oversize flagged.
Chosen GERS `bac1fe32-5420-4cad-91c9-5a627d820c22` v1, score 53.1, dist 0.1 m,
area 281 m², margin 52.7, sources OpenStreetMap, Overture height None, name 'Hayden Heritage Center', evidence ['dist 0.1m', "name-sim 0.53 'Hayden Heritage Center'"].
Anchor = footprint ring vertex-mean (-107.26075395, 40.49640875), never the NRHP point [-107.26059503699997, 40.49641213500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.6×10.5 m block (u at 7.9°, front +v), hip roof, 2 stories.
2. Openings/features: 6 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.7 m / total 9.4 m — two-story depot + tile hip/photo.
Gaps/inference: one-story wing/dock simplified within rectangle; tile color roof. Mapillary not used.

## Judge reviews

# Independent judge — 92001409 Hayden Depot (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2.5/4/3 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: one-story baggage/freight wing and loading dock absorbed into full-height 2-story hip block; rectangular trackside bays and sliding baggage doors absent
footprintProblem: oversize — bays/dock inflate footprint vs documented 83x26ft
