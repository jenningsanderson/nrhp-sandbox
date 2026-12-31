---
nrhp_ref: '82002328'
name: Dragon Run Farm
state: delaware
county: new_castle
city: Kirkwood
address: McCoy Rd.
gers_id: a427801b-95e7-4447-ba55-ed6b9e49b1db
overture_version: 1
status: finished
lon: -75.67314936666666
lat: 39.56275625
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002328
anchor:
  lon: -75.67314936666666
  lat: 39.56275625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f4ed6eaf16eb52c0e5e7d03307c843409764d30014eb52c0093ab58e05c84340f6e2d58313eb52c07f08bb7207c8434055e5d6ff14eb52c01f14ef5b08c843401f8df96f14eb52c0bfbdc6890ac843401f1494a215eb52c08f1f85460bc84340f4ed6eaf16eb52c0e5e7d03307c84340
  bbox:
  - -75.6732596
  - 39.5626696
  - -75.6730661
  - 39.5628441
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002328 — Dragon Run Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

An "L"-shaped, two-story, five-bay gable roof frame house... asymmetrically placed facade windows... six-over-six sliding sash... Two brick interior end chimneys break the ridge of the standing seam metal roof. A shed roof porch shelters the rear entrance... gable roof, open porch on the facade. Photos 21-23: white weatherboard, main block + lower ell, metal roofs.

## Match decision

Top candidate, point-in-footprint, exact farmhouse name; barn candidate 12a3dbfb rejected by name/use. L footprint decomposes cleanly into 15.1x6.9 m main block + 6.8x7.9 m wing. Chosen GERS a427801b-95e7-4447-ba55-ed6b9e49b1db v1, score 111.4,
dist 0.0 m, area 158.7 m2, Overture height None,
name 'Dragon Run farmhouse', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.86 'Dragon Run farmhouse'"]. NRHP point [-75.67316913299999, 39.562807672000076]
(never the anchor). Anchor = footprint ring vertex-mean
(-75.67314936666666, 39.56275625), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   chimneys/dormers/porches as documented.

Heights: eave 5.6 m, total 8.6 m. Main eave 5.6/ridge 8.2 m, chimneys 8.6 m from two-story proportions in Photos 21-23; no Overture height.

## Uncertainties

Wing/main height split and porch positions inferred from Photos 21-23; outbuildings/barn not modelled; anchor unverified. Unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge — 82002328 Dragon Run Farm (separate critical judge, NJ13)

Final scores: 3.5/3.0/3.5/4.0/4.5 = 3.7
Verdict: PASS
Largest discrepancy: Facade windows are placed on a regular five-bay rhythm despite the nomination's asymmetrically placed facade windows, and the ell reads almost as tall as the main block.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — point-in-footprint, exact 'Dragon Run farmhouse' name, barn candidate rejected; L footprint decomposes cleanly into 15.1x6.9 m main block + 6.8x7.9 m wing, matching Photos 21-23.
Justification: Two-story five-bay gable main block with lower gabled ell, two interior-end ridge chimneys plus ell chimney, gable-roof facade porch and shed-roof rear porch all present. White weatherboard palette and grey standing-seam metal roof match text/photos (render shading darkens walls). Openings count/rhythm broadly right but regularised against the documented asymmetry; unseen elevations inferred. No regression/over-complication; silhouette details (chimneys, porches) verified against photos.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
