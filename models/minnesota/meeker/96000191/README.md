---
nrhp_ref: '96000191'
name: Universal Laboratories Building
state: minnesota
county: meeker
city: Dassel
address: 901 First St. N.
gers_id: 29bb3174-e428-43c1-8ade-a6b04bc1b828
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.3078084625
lat: 45.0862353125
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000191
sculpt: sculpt.py
anchor:
  lon: -94.3078084625
  lat: 45.0862353125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000f266a0eb59357c0f1530bdb058b4640d489bac5b29357c0924bd2eb058b46405723bbd2b29357c0efffe384098b4640bd337ff1b19357c096fc998b098b4640cf705ef7b19357c095f661180b8b464004f74dabb29357c0187959130b8b46404bd4c1b0b29357c00b3b31900c8b4640207a5226b59357c0d683937e0c8b46400f266a0eb59357c0f1530bdb058b4640
  bbox:
  - -94.3079315
  - 45.0861162
  - -94.3077358
  - 45.0863209
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000191 — Universal Laboratories Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 wood-frame industrial building, silver-painted pressed-metal siding resembling brick, composition shingles, concrete foundation: two gable blocks - two-story south block N-S ridge abutting taller north block E-W ridge; small gable freight-elevator wing east at junction; irregular rectangular mostly-boarded windows mainly on two-story block; personnel door south, sliding equipment door west over loading dock; 1952/53 rooftop monitor west of north block; painted UNIVERSAL LABORATORIES lettering (not modelled). Photo viewed.

## Match decision

Point-in-footprint score90 dist0 area274m2, margin56.8 over west neighbour (rejected, separate seed-company building). Outline L-shape matches two blocks+east wing.
Chosen GERS `29bb3174-e428-43c1-8ade-a6b04bc1b828` v4, score 90.0, dist 0.0 m, area 273.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.3078084625, 45.0862353125), never the NRHP point [-94.30789852499998, 45.08624739600003].
Frame 22.4×15.18 m at 271.15°, front at +v, centre offset (1.78, -1.89).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 7.0 m / total 10.5 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.72, 0.72, 0.7, 1], roof [0.25, 0.24, 0.23, 1], accent [0.45, 0.46, 0.48, 1], texture metal.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96000191 Universal Laboratories Building

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: model is a near-rectangular 22x10 m pair of blocks and does not follow the L-shaped footprint/two-block orientation; regular window grid contradicts irregular mostly-boarded openings
footprintProblem: wrong-shape

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: silver pressed-metal industrial building, taller north block with E-W ridge abutting two-story south block with N-S ridge, east freight-elevator wing, rooftop monitor, irregular boarded windows, loading dock. Model includes monitor, wing, chimney and dock, and grey metal palette is apt, but massing fills a rectangle, ridge relationship is muddled in render, and windows are a regular two-floor grid on all elevations rather than irregular/boarded. Lettering absent.

Regression/detail check: Regression/detail: over-regular windows are the defect — regular square openings should not be invented where evidence says irregular. Silhouette monitor present; no signage modelled.
