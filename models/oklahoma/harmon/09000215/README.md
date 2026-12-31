---
nrhp_ref: 09000215
name: United States Post Office Hollis
state: oklahoma
county: harmon
city: Hollis
address: 120 N. 2nd St.
gers_id: e81cddb2-e70e-4bcc-9ac6-3d6922ebe08a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.92013724
lat: 34.68252244
eave_height_m: 5.2
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000215
sculpt: sculpt.py
anchor:
  lon: -99.92013724
  lat: 34.68252244
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000021df7f7e3fa58c0d1cb28965b5741408bbbe6fae3fa58c0373bad365a57414010d72082e0fa58c043458b225a574140ec5c6276e0fa58c017c8a29f5f574140f7fb0ffae3fa58c09f7d9bb45f5741404afa6afde3fa58c0a688c21d5e5741400245d1a8e5fa58c0a083d3275e5741401382b0aee5fa58c0cbc639a05b574140021df7f7e3fa58c0d1cb28965b574140
  bbox:
  - -99.9202687
  - 34.6824382
  - -99.9199501
  - 34.6826082
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 09000215 — United States Post Office Hollis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting judge; exterior photo not viewed (mural pages rendered). No judge scores claimed.

## Evidence

1930s Art Deco/Modern Movement one-story buff-brick post office with basement, nearly square plan, east symmetrical facade in three sections, seven steps to double-door entry with transom, large flanking windows, concrete center section with stamped name and three stylized wheat shafts, tall slender windows with concrete panels below, north/south five window spaces, west chimney. Text read; Photos PDF exterior pages not in rendered set, interior mural photos viewed - exterior from Section 7.

## Match decision

Chosen candidate 0 score 37.6 dist 2.4m area 442.2m2, margin 33.1 over next; footprint L-shape (main east block + west wing) modelled as documented. Chosen GERS `e81cddb2-e70e-4bcc-9ac6-3d6922ebe08a` v4, score 37.6, dist 2.4 m, area 442.2 m², sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.92013724, 34.68252244), never the NRHP point (-99.92004445899994, 34.68262823400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 3/3/3/4/4 HELD): seven entry steps, five tall window spaces each side of centre (and five N/S), centre concrete/wheat panel lowered, concrete panels below tall windows.

Heights eave 5.2 m / total 5.7 m from story count and photo proportion. Palette wall [0.82, 0.74, 0.58, 1], roof [0.55, 0.52, 0.48, 1], accent [0.35, 0.3, 0.24, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 09000215

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: east facade under-modelled: five steps vs documented seven, four tall windows per side vs five window spaces, centre concrete/wheat panel too plain and high
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

One-storey buff-brick flat-roof massing and strong match (score 37.6, 2.4m) are sound; exterior judged from Section 7 only (rendered photos are interior mural). West wing/chimney plausible but unverified visually. Regression/detail: window rhythm regular, wheat shafts present as three strips, stamped name correctly not lettered; no invented dormers.
