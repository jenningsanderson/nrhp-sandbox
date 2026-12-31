---
nrhp_ref: '82000253'
name: Welch, Edward, House
state: idaho
county: ada
city: Boise
address: 1321 E. Jefferson St.
gers_id: 039506f4-23fc-47d1-83b5-87a3b3627956
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.17815300000001
lat: 43.607057499999996
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000253
sculpt: sculpt.py
anchor:
  lon: -116.17815300000001
  lat: 43.607057499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000deb06d51660b5dc09f909db7b1cd454061c3d32b650b5dc02db5de6fb4cd4540b9a64066670b5dc002ba2f67b6cd45403694da8b680b5dc07495eeaeb3cd4540deb06d51660b5dc09f909db7b1cd4540
  bbox:
  - -116.178256
  - 43.606986
  - -116.17805
  - 43.607129
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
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

# 82000253 — Welch, Edward, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-story stucco bungalow, squarish body roof hipped to short front-to-back ridge, low-pitched front-facing gable on figure-four brackets over broad slightly outset two-story bay at right front, deeper two-story ell midway back left with entry hall and screened porch under hip-and-ridge, enclosed front porch around left front corner with parapeted corners and shed roofs, large multiple-light porch windows, living-room windows grouped three. Photo view from east-northeast.

## Match decision

Chosen 039506f4 dist1.4 area138m2 12.8x10.8m squarish body; near-equal c8a8cf75 dist2.8 area172m2 is adjacent house and cannot be excluded on size alone, hence unsure-match. Extant 2019/2024 heritage tour (address given there as 1310, noted as discrepancy).
Anchor = footprint ring vertex-mean (-116.17815300000001, 43.607057499999996), never the NRHP point
(-116.17806169899995, 43.607088565000026).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -31.2 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.4 m / total 9.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.76, 0.7, 0.6, 1], roof [0.44, 0.4, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Identity between two adjacent footprints unresolved; porch enclosure simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000253 Welch, Edward, House (stage-3)
Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Enclosed front porch and screened ell porch are token shed slabs, rear ell is blank, and chimney appears detached above the roof in one view.
footprintProblem: unsure-match
Evidence: NPS/photo: two-story stucco bungalow squarish hip-to-ridge body, low front gable on figure-four brackets over outset two-story bay, deeper left ell screened porch, enclosed corner porch parapeted corners/multiple-light windows. Render: stucco mass, front bay and grouped windows present but bay glazing oversized slabs. Near-equal adjacent footprint cannot be excluded, cap unsure-match. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: front-facing gable on figure-four brackets and parapeted enclosed-porch corners do not read; screened ell porch is a token shed
footprintProblem: unsure-match
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (stucco mean [0.76,0.70,0.60]) at az45/225 against the NPS photo. Squarish hip-roof body, outset bay and grouped windows are present; identity against the near-equal adjacent footprint is unproven, capping footprint fit at 2.
