---
nrhp_ref: '82000256'
name: Wolters Double Houses
state: idaho
county: ada
city: Boise
address: 712-16, 720-22 N. 8th St.
gers_id: 1a03603b-54a9-4782-9a06-d0c729678a37
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19805174999999
lat: 43.62049225
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000256
sculpt: sculpt.py
anchor:
  lon: -116.19805174999999
  lat: 43.62049225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000024253d0cad0c5dc07d40a03369cf4540f6ee8ff7aa0c5dc0fd82ddb06dcf4540014f5ab8ac0c5dc0802daf5c6fcf454047c7d5c8ae0c5dc0cf66d5e76acf454024253d0cad0c5dc07d40a03369cf4540
  bbox:
  - -116.198168
  - 43.620398
  - -116.197935
  - 43.620586
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000256 — Wolters Double Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

pair of two-story bungaloid stone and stucco half-timber apartment buildings from identical plans, first story random-course rock-faced stone, second stucco/half-timber, lateral ridgebeams, large brackets, low wide gabled dormers centre front with shingle sides, centred front porches outset on squared posts, two-story beveled window bay each sidewall with small roofs, U-shaped plans halved front to back, rear extensions and porches; House A enclosed balcony/sun porch, House B open balcony space and stone porch walls. Photo left-to-right houses A and B, view from southwest.

## Match decision

House B/A footprints 1a03603b area188m2 and 4ff30518 area130m2 are the identical pair offset along Eighth; 986ae9cc rejected as neighbour across Hays. Both modelled, anchor on first, hence one-of-several. Extant in Fort Street district.
Anchor = footprint ring vertex-mean (-116.19805174999999, 43.62049225), never the NRHP point
(-116.19808096199995, 43.62055677700005).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.9 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.0 m / total 10.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.74, 0.68, 0.58, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Half-timbering as trim bands; beveled bays squared; rear porches simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000256 Wolters Double Houses (stage-3)
Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Centred porches and low wide dormers are token slabs/triangles, half-timbering absent, and side beveled bays render as huge dark slabs.
footprintProblem: one-of-several
Evidence: NPS/photo: identical pair two-story bungaloid, stone first story stucco/half-timber second, lateral ridges, large brackets, gabled dormers shingle sides, outset porches squared posts, two-story beveled side bays, rear extensions/balconies. Render: both houses, two-tone split and stucco texture present; stone lower dark band, brackets/balcony differences lost. One-of-several not a cap. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: the identical pair's roofs merge into one dominant mass and stone/half-timber differentiation is weak
footprintProblem: one-of-several
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (mean [0.74,0.68,0.58]) at az45/225 against the NPS pair photo. Both houses, centred porches with posts/rails, dormers, half-timber bands and beveled side bays are present; one-of-several is not a cap, the mean is.
