---
nrhp_ref: 100002289
name: Bain Cabin
state: colorado
county: gilpin
city: Rollinsville
address: 501 Shoshoni Camp Rd.
gers_id: 161d4387-3e02-4e09-8be3-a3a2b1d3e1be
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.49252575
lat: 39.926336475
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002289
sculpt: sculpt.py
anchor:
  lon: -105.49252575
  lat: 39.926336475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003ec0a442865f5ac0f81c588e90f64340e01c6448845f5ac07a3df3cd91f64340ce97cdd2845f5ac05b7a34d593f643402c3b0ecd865f5ac0449ac29492f643403ec0a442865f5ac0f81c588e90f64340
  bbox:
  - -105.4926026
  - 39.9262865
  - -105.4924489
  - 39.9263865
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002289 — Bain Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only (Photos PDF not digitized).

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1935 one-story stone cabin 16x24ft rectangular east-west, side-gable roof log rafters exposed, log-stacked gable ends, hand-stacked uncut mortared local stone walls, north rear no fenestration stone fireplace chimney near west end, west two large picture windows, south front chamfered SW corner picture window, wood deck west half, French door, sliding/fixed windows east, two small east additions (shed + plywood gable bathroom) not modelled in detail. Photos PDF not digitized.

## Match decision

Chosen GERS `161d4387-3e02-4e09-8be3-a3a2b1d3e1be` v1, score 38.7, dist 1.3 m,
area 83 m², sources OpenStreetMap. score38.7 dist1.3m sole candidate; footprint 11.1x7.4m vs cabin 7.3x4.9m+deck/additions, oversize flagged.
Anchor = footprint ring vertex-mean (-105.49252575, 39.926336475), never the NRHP point
(-105.49255864799994, 39.926374863000035).

## Model / stages / palette / heights

1 stone side-gable block; 2 west picture windows, south door/windows, blank north; 3 deck+rail, stone chimney, east low additions. Palette grey stone, shake/metal roof.

Heights eave 2.9 m / total 4.6 m: Eave 2.9/total 4.6m inferred one-story cabin.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 100002289 Bain Cabin (gilpin, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Text-only: stone side-gable cabin, deck and picture windows present, but two picture windows float detached from wall, chimney is oversized, and log gable ends/east additions are crude.
footprintProblem: too-big

Footprint 11.1x7.4m vs 16x24ft cabin plus deck/additions, oversize. Stone palette correct.
