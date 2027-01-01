---
nrhp_ref: '75000996'
name: Trinity Episcopal Church
state: minnesota
county: meeker
city: Litchfield
address: 400 N. Sibley Ave.
gers_id: d3b4696d-ebdb-44b0-aa2b-9247b226817a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.5277083
lat: 45.1301207375
eave_height_m: 4.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000996
sculpt: sculpt.py
anchor:
  lon: -94.5277083
  lat: 45.1301207375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008849b890c7a157c039d62027a790464016fbcbeec9a157c05118ef22a79046408d5cdcebc9a157c0a6f4a7e8a3904640b4dda925c2a157c088adeaf6a3904640263acb2cc2a157c08a1ef818ac904640cbd1883ec4a157c037209d15ac904640ad73c23ac4a157c0e0e64306a890464052a92391c7a157c0cea96400a89046408849b890c7a157c039d62027a7904640
  bbox:
  - -94.52795
  - 45.1300021
  - -94.5274748
  - 45.130252
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000996 — Trinity Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Wooden board-and-batten Episcopal church: nave three 17ft bays 26ft wide ~54ft long, chancel two 10ft bays 18ft wide, north transept original, south transept + bell tower added matching, shed vestry north of chancel, parish school east now parish hall; steep 60deg roofs, dormers with bracketed hoods (4, one concealed by tower); paired trefoiled square-head side windows; large west window interlaced tracery, pointed triangular chancel window; horizontal sill band, weatherboard wainscot panels with crossed boards under windows. Photos viewed (large lancet detail).

## Match decision

Named point-in-footprint score115 dist0 area620m2, margin96. Complex footprint merges church+parish hall; nave/chancel/transepts/tower modelled in western/central portion, parish hall as lower east block; internal subdivision inferred, identity_held complex.
Chosen GERS `d3b4696d-ebdb-44b0-aa2b-9247b226817a` v2, score 115.0, dist 0.0 m, area 619.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.5277083, 45.1301207375), never the NRHP point [-94.52750105999996, 45.13006029700006].
Frame 27.44×37.27 m at 90.29°, front at +v, centre offset (0.7, 0.36).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 4.6 m / total 9.5 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.25, 0.24, 0.23, 1], accent [0.4, 0.3, 0.22, 1], texture wood.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 75000996 Trinity Episcopal Church

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: complex footprint merges church and parish hall with inferred internal subdivision; dormers modelled on one roof slope only
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Text/photo detail: board-and-batten nave/chancel/transepts, steep roofs, bell tower, paired trefoiled side windows, large interlaced west window, crossed-board wainscot. Model massing (nave, transept, tower, lower parish hall) and white wood palette are recognisable and steep roofs read well. Openings are generic gothic rather than paired trefoiled, west door overlaps the large window zone, crossed wainscot is missing, and only three dormers on one slope vs four documented (one concealed by tower).

Regression/detail check: No regression into over-complexity; window spacing regular. Silhouette: tower pyramid cap present, dormer count/side incomplete, no spurious spire/statue confusion.
