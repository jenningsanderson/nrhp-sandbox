---
nrhp_ref: 81000105
name: Hornbek House
state: colorado
county: teller
city: Florissant
address: CR 1
gers_id: 426fbd56-8af5-483c-80bf-130d46fbe63f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.28285944
lat: 38.92636111
eave_height_m: 3.2
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000105
sculpt: sculpt.py
anchor:
  lon: -105.28285944
  lat: 38.92636111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000029b3412619525ac06770a5e8927643402fb8301c19525ac07eda4d95947643400a383a9d1a525ac0ef4d78ae94764340b134f0a31a525ac07fc6e0bc937643406fcf98ee1a525ac0fc43e9c193764340c8a1348a1b525ac0f63efacb9376434081dbc9961b525ac01b63cc02927643402e6ddd721a525ac0bb2c81ef91764340162b0f771a525ac0ebf8d4569176434076acad3319525ac06243dc419176434029b3412619525ac06770a5e892764340
  bbox:
  - -105.2829339
  - 38.9263079
  - -105.2827826
  - 38.9264124
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000105 — Hornbek House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1878 1.5-story massive squared-log V-notched flush-crowned house steep cedar-shingle gable board-batten gable ends low brick chimney centered, three stages west bedroom wing parlour-kitchen wing north well-room addition square-notched, T-plan farmhouse front door into kitchen, Greek Revival window trim west wing. Relocated bunkhouse/barn/carriage house not modelled. Photo 1 in cache batch.

## Match decision

Chosen GERS `426fbd56-8af5-483c-80bf-130d46fbe63f` v1, score 54.9, dist 10.1 m,
area 116 m², sources OpenStreetMap. score54.9 name-sim1 Hornbek House dist10.1m margin38.7; footprint 12.8x11.2m T-plan envelope.
Anchor = footprint ring vertex-mean (-105.28285944, 38.92636111), never the NRHP point
(-105.28283625299997, 38.92621806200003).

## Model / stages / palette / heights

1 steep gable log main + cross wing T-plan; 2 door/windows both wings upper gable windows; 3 low central chimney, well-room lean-to. Palette squared logs cedar roof.

Heights eave 3.2 m / total 6.2 m: Eave 3.2/total 6.2m steep 1.5-story gable.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 81000105 Hornbek House (teller, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2.5/3.5/4 = 3.10
Verdict: HELD
Largest discrepancy: Steep-gable log T-plan present but roof planes overshoot, one window floats detached, chimney is oversized vs low brick chimney in photo, and well-room/wing division is crude.
footprintProblem: none

Footprint named, T envelope good. Squared-log/cedar palette plausible.
