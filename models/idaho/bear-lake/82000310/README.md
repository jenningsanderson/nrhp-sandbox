---
nrhp_ref: '82000310'
name: Henry Stoker House and Outbuildings
state: idaho
county: bear-lake
city: Paris
address: 192 S. 2nd East
gers_id: 8e001bd5-b96d-4aa4-973d-f65b04e85fe1
overture_version: 2
status: finished
held_reason: null
lon: -111.39553649999999
lat: 42.2228385
eave_height_m: 3.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000310
sculpt: sculpt.py
anchor:
  lon: -111.39553649999999
  lat: 42.2228385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f439d27451d95bc06f92301d841c4540d79c28ae4fd95bc08dabdbea831c4540f5b5d37b4fd95bc0bb3775d4871c454012537d4251d95bc09d1eca06881c4540f439d27451d95bc06f92301d841c4540
  bbox:
  - -111.3955967
  - 42.2227758
  - -111.3954763
  - 42.2229012
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000310 — Henry Stoker House and Outbuildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mansard rectangular brick block one-and-a-half stories facing East Second, gable ell rear with hipped entry porch facing South Second East; facade symmetrical centered entry flanking windows beneath round-headed wall dormers in mansard shoulder, another window/dormer narrow east end; cast lintels/sills, scroll-sawn dormer trim, two corbelled chimneys inset from ends; rear frame shiplap, porch hipped on Tuscan columns, entry left, pair two-over-two center, third window right. Log outbuilding and Paris barn also on property. Photo from southeast.

## Match decision

Nearest 8e001bd5 v2 dist6.5m area119m2 bbox9.9x13.9, size/plan converge with mansard main + frame ell; point lies east in street. Next candidate 35.7m rejected.
Candidate 8e001bd5-b96d-4aa4-973d-f65b04e85fe1 v2 score 33.5 dist 6.5m area 118.6m2.
Anchor = footprint ring vertex-mean (-111.39553649999999, 42.2228385), never the NRHP point
(-111.39540505699995, 42.22281356700006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.4 m / total 7.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.8, 0.68, 0.52, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Outbuildings not modelled; dormer scrollwork simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Rear frame ell is a plain cream secondary volume with blank sides; south mansard has three dormers over centred entry
footprintProblem: none

Mansard is a true two-slope profile with round-headed wall dormers, two inset chimneys and east-end dormer/window; footprint 119 m2 fits main block plus ell with no slab. But documented symmetrical facade (centred entry, flanking windows/dormers) is not cleanly read, ell shiplap is untextured cream with blank east/west walls and weak hipped porch, and sash carry cross grids. Below pass mean.

Fix round (stage-5, candidate byte-identical, no stage-4): rear ell in wall material with east/west side openings and documented pair+third south windows; porch beam + stouter columns, centred-entry pilasters, north/west main openings, plain sash (cross grids removed). Scores/verdict unchanged pending re-judge.

Final scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Rear ell shiplap carries brick wall texture and pyramid hip behind porch; facade symmetry imperfect with three dormers
footprintProblem: none
Fixes verified: rear ell in wall material with east/west openings and documented south window pair plus third window, porch beam/stouter columns, centred-entry pilasters, north/west openings, plain sash. True two-slope mansard, round-headed dormers, two inset chimneys and 119 m2 footprint filled without slab.
