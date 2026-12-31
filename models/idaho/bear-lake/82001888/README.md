---
nrhp_ref: '82001888'
name: James Collings Jr. House
state: idaho
county: bear-lake
city: Paris
address: S of Paris on US 89
gers_id: d3c12de5-3fb8-41e4-9c0c-aaef710a682c
overture_version: 1
status: finished
held_reason: null
lon: -111.40061750000001
lat: 42.2166025
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001888
sculpt: sculpt.py
anchor:
  lon: -111.40061750000001
  lat: 42.2166025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000056d72f8a4d95bc0c4ebfa05bb1b4540056d72f8a4d95bc096cff23cb81b454042edb776a2d95bc096cff23cb81b454042edb776a2d95bc0c4ebfa05bb1b4540056d72f8a4d95bc0c4ebfa05bb1b4540
  bbox:
  - -111.400694
  - 42.21656
  - -111.400541
  - 42.216645
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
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

# 82001888 — James Collings Jr. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Frame sturdy proportions on rise by highway: side-facing gabled block with cross-facade shed porch and gabled ell centered rear framed by shed porches; front entrance raised two steps centered flanked by rectangular windows boarded; single brick chimney left side; facade wide vertical siding, ends/ell lap siding; Greek Revival allusion, slender Tuscan porch columns, bed molding/eave returns, milled garland string under front eave. Granary east, outhouse behind. Photo from southwest.

## Match decision

Point-in d3c12de5 v1 score90 dist0 area119m2 bbox12.6x9.4 fits main+rear ell; small eastern candidate is granary, rejected for house.
Candidate d3c12de5-3fb8-41e4-9c0c-aaef710a682c v1 score 90.0 dist 0.0m area 118.5m2.
Anchor = footprint ring vertex-mean (-111.40061750000001, 42.2166025), never the NRHP point
(-111.40057641099997, 42.21662632700003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.8 m / total 6.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.55, 0.48, 0.4, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Granary/outhouse not modelled; garland string simplified to band.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/2/4 = 3.0
Verdict: HELD
Largest discrepancy: Walls render dark brown against light siding in photo; vertical-siding facade not differentiated from lap-siding ends/ell
footprintProblem: none

West front has cross-facade shed porch, centred door flanked by windows, slender columns and garland band; rear gabled ell and single chimney are present and 119 m2 footprint is filled. Material colour is far too dark, gable/ell roofs read pyramidal from ends, openings are sparse with cross grids, and shed porches framing ell are barely legible. Held on materials/mean.

Fix round (stage-5, candidate byte-identical, no stage-4): walls lightened to light siding per photo; vertical-siding battens on west facade only vs lap ends/ell; ell shed porches given decks+posts; added ell/gable openings, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Front porch columns barely legible behind battens; gable herringbone UVs
footprintProblem: none
Fixes verified: walls lightened to light siding per photo, vertical-siding battens on west facade vs lap ends/ell, ell shed porches with decks/posts, added ell/gable openings, plain sash. Cross-facade shed porch, centred door flanked by windows, rear gabled ell and single chimney present; 119 m2 footprint filled.
