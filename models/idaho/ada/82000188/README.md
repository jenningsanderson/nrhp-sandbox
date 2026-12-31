---
nrhp_ref: '82000188'
name: Henry Coffin House
state: idaho
county: ada
city: Boise
address: 1403 Franklin St.
gers_id: cede1874-88d8-4c51-b086-da1e4dc77f16
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2066159
lat: 43.62370125
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000188
sculpt: sculpt.py
anchor:
  lon: -116.2066159
  lat: 43.62370125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000012bd8c62390d5dc07da7131ad2cf4540f67ea31d370d5dc0453af2f6d6cf45406c4da901390d5dc0d94fb5ccd8cf4540f4cbbb453b0d5dc0404173e7d3cf454012bd8c62390d5dc07da7131ad2cf4540
  bbox:
  - -116.2067427
  - 43.6235993
  - -116.206489
  - 43.6238037
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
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

# 82000188 — Henry Coffin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story brick veneer house with stone and shingle trim, squarish hip-roofed plan with shallow gabled ells on three principal elevations, massive stone-based Tuscan-columned one-story porch and balcony outset at right front running left around polygonal corner bay, stone sills and continuous lintels, ell-gables filled with stained square shingles with diamond-segmented round lights, crest finials (photo from north-northeast)"

## Match decision

Nearest outline 11.5x20.3 m is wider than the squarish house plus porch in the photo, conflating side mass; house inset at photo scale on the front edge with demoted plinth remainder. Next candidate 21 m away rejected as neighbour.
Chosen GERS cede1874-88d8-4c51-b086-da1e4dc77f16 v2 score 28.9 dist 11.1 m
area 221.3 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.2066159, 43.62370125), never the NRHP point
(-116.20646567099999, 43.623856732000036).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from documented dimensions
where given and photo proportion. Wall [0.74, 0.64, 0.5, 1], roof [0.38, 0.33, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Inset centering within merged outline; rear sleeping porch not modelled separately.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: merged outline wider than the squarish house leaves demoted plinth remainder
footprintProblem: too-big
Hip roof with gabled ells, columned porch/balcony wrapping the polygonal bay and brick walls are recognisable, but side/rear elevations are sparse and the over-wide footprint/plinth caps the verdict.
Fix round (stage-5): demoted plinth quieted (0.12 m, inset 0.25 m, cap strictly inside outline); side/rear elevations windowed both floors; diamond lights added in ell gables. Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: over-wide merged outline still leaves plinth remainder along the front/side in plan
footprintProblem: too-big
Hip roof with gabled ells, columned porch/balcony wrapping toward the polygonal bay, diamond lights now in the ell gables, and side/rear windows on both floors all read in renders. Porch/balcony is a flat cream slab with a token pediment, windows are a tall narrow invented grid, and brick is pale tan. The 0.12 m inset plinth no longer overshoots but still covers the wider-than-house outline, capping footprint fit at 2.
