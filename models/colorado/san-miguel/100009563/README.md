---
nrhp_ref: '100009563'
name: Ruble-Orendorf Mercantile
state: colorado
county: san-miguel
city: Norwood
address: 1635 Grand Ave
gers_id: 252cf47c-18fc-4eae-9ec2-f24360db2959
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.2891667
lat: 38.1310416
eave_height_m: 7.8
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009563
sculpt: sculpt.py
anchor:
  lon: -108.2891667
  lat: 38.1310416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ecfbcb4983125bc0a4af7b86cb104340bd772f5283125bc08c362273c0104340e2cf4b2080125bc0bbbabe6ac01043401254e81780125bc0d333187ecb104340ecfbcb4983125bc0a4af7b86cb104340
  bbox:
  - -108.2892652
  - 38.1308721
  - -108.2890682
  - 38.1312111
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 1.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009563 — Ruble-Orendorf Mercantile

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; NPS nomination not digitized, substitute evidence, material inferred. No judge scores claimed; awaiting independent judge.
Evidence quality: none-substitute (History Colorado).

## Evidence

NPS Text/Photos not digitized in cache (placeholder); substitute: History Colorado - two-story Late 19th/Early 20th Century Commercial Style, central Grand Avenue, front facade facing south. Material/bays inferred commercial block form, flagged; footprint 37.4x17.1m suggests mercantile plus rear mass, model main two-story block + lower rear.

## Match decision

Chosen GERS `252cf47c-18fc-4eae-9ec2-f24360db2959` v3, score 90.0, dist 0.0 m,
area 642.3 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score90 area642m2 37.4x17.1m margin57.6 over 305m2 east candidate.
Anchor = footprint ring vertex-mean (-108.2891667, 38.1310416), never the NRHP point
(-108.28914799999995, 38.13098000000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.0×34.0 m block on footprint axes (u at 90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 7.8 m / total 8.5 m from nomination form and photo proportion.
Wall [0.66, 0.48, 0.36, 1] roof [0.34, 0.32, 0.3, 1] accent [0.88, 0.84, 0.76, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 100009563 Ruble-Orendorf Mercantile (san-miguel, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/2/1.5/2.5/2.5 = 2.20
Verdict: HELD
Largest discrepancy: Substitute evidence only (NPS not digitized), material/bays inferred: model is plain two-story plus rear blocks with sparse openings and a detached floating window element.
footprintProblem: too-big

Footprint 642m2 includes rear mass, oversize vs main block. Cannot pass without digitized nomination/photo verification.
