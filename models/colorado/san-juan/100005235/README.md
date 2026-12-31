---
nrhp_ref: '100005235'
name: Frisco-Bagley Mine and Tunnel
state: colorado
county: san-juan
city: Silverton
address: 820 Cty Rd. 9
gers_id: f509ba88-256d-42f7-a392-859eae1200ee
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.5807951
lat: 37.9327396
eave_height_m: 9.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005235
sculpt: sculpt.py
anchor:
  lon: -107.5807951
  lat: 37.9327396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001904560e2de55ac0cfc2f92f6bf74240a63fa0d82fe55ac071f4424b68f74240c196b2672ae55ac0a1e52fe35cf74240d4522fae27e55ac064c10ead5ff742401904560e2de55ac0cfc2f92f6bf74240
  bbox:
  - -107.5810453
  - 37.9325222
  - -107.5805469
  - 37.9329586
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005235 — Frisco-Bagley Mine and Tunnel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; NPS nomination not digitized, substitute evidence; ruin/skeletal condition not modelled. No judge scores claimed; awaiting independent judge.
Evidence quality: none-substitute (History Colorado).

## Evidence

NPS Text/Photos not digitized in cache (placeholder); substitute: History Colorado - 1912 prefabricated concentration mill, components pre-cut/coded in Silverton, majority equipment single level sheltered by gable-roof superstructure, rare surviving superstructure; weathered multi-story wooden mill, massive post-and-beam. Tunnel/structure not modelled.

## Match decision

Chosen GERS `f509ba88-256d-42f7-a392-859eae1200ee` v1, score 61.7, dist 8.3 m,
area 854.0 m², sources OpenStreetMap. score61.7 dist8.3m area854m2 named Frisco Mill, polygon-overlap, margin31.7; footprint 49.4x17.8m.
Anchor = footprint ring vertex-mean (-107.5807951, 37.9327396), never the NRHP point
(-107.58099178594469, 37.93268959918478).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.0×17.0 m block on footprint axes (u at 127°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 9.0 m / total 12.5 m from nomination form and photo proportion.
Wall [0.55, 0.47, 0.38, 1] roof [0.42, 0.38, 0.34, 1] accent [0.8, 0.76, 0.68, 1] texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 100005235 Frisco-Bagley Mine and Tunnel (san-juan, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2/3/3.5 = 2.80
Verdict: HELD
Largest discrepancy: Substitute evidence only (NPS not digitized): long gable superstructure present but prefabricated mill detail, equipment levels and ruin/skeletal condition are not modelled; openings are a generic row.
footprintProblem: none

Footprint named Frisco Mill, 49.4x17.8m, plausible. Weathered wood palette plausible. Cannot pass on substitute evidence alone without photo verification.
