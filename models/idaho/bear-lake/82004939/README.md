---
nrhp_ref: '82004939'
name: Sam Athay House
state: idaho
county: bear-lake
city: Paris
address: 20 W. 2nd North
gers_id: 3c5a18b5-8150-4459-93ec-36d1b57c0779
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4020465
lat: 42.231503
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004939
sculpt: sculpt.py
anchor:
  lon: -111.4020465
  lat: 42.231503
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e21e4b1fbad95bc029779fe3a31d4540889fff1ebcd95bc07023658ba41d4540705d3123bcd95bc0ba9f53909f1d4540cadc7c23bad95bc0ba9f53909f1d4540e21e4b1fbad95bc029779fe3a31d4540
  bbox:
  - -111.402108
  - 42.231432
  - -111.401985
  - 42.231584
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004939 — Sam Athay House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Queen Anne appearance, core one-story rectangular frame lateral ridge, tent-roofed half-octagonal ell left front, shed porch at intersection with turned posts, small pedimental gable above perforated arch-screen between posts approaching pair of front doors (main and ell), spindlework, shaped/fishscale shingles main gables; additional ell and east secondary porch right rear on square posts; shiplap. Photo from southeast.

## Match decision

Nearest 3c5a18b5 v2 dist8.5m area158m2 bbox10.1x16.8, too deep north; house inset south-aligned, north remainder plinth. Next candidates 16m+ rejected. Point east offset noted.
Candidate 3c5a18b5-8150-4459-93ec-36d1b57c0779 v2 score 31.5 dist 8.5m area 157.9m2.
Anchor = footprint ring vertex-mean (-111.4020465, 42.231503), never the NRHP point
(-111.40188233999999, 42.23152703100004).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 6.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Perforated arch/spindlework simplified; rear porch approximated.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: 158 m2 outline too deep north; cream plinth strip dominates plan behind south-aligned house
footprintProblem: too-big

South front shows pair of doors under shed porch, small pedimental gable, half-octagonal tent-roofed ell and cream shiplap, matching southeast photo in broad terms. Roof mass is overscaled, north elevation blank, spindle/arch-screen detail absent, openings cross-gridded. House is inset on oversize footprint. Footprint cap applies.

Fix round (stage-5, candidate byte-identical, no stage-4): quiet earth plinth (cap remains); main ridge and tent-ell cone lowered, fishscale gable wall material, north/east openings added, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: 158 m2 outline too deep north; plinth strip dominates plan behind south-aligned house
footprintProblem: too-big
Fixes verified: quiet earth plinth, main ridge and tent-ell cone lowered, fishscale gable in wall material, north/east openings added, plain sash. South pair of doors under shed porch, small pedimental gable and half-octagonal tent ell present; spindle/arch-screen detail absent. Footprint cap applies.
