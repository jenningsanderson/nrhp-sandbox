---
nrhp_ref: 84002076
name: Berg, William H., House
state: nevada
county: nye
city: Round Mountain
address: Mariposa and Davis Sts.
gers_id: 09be45ed-ccf5-41dd-b861-761c921cf69b
overture_version: 1
status: finished
held_reason: null
lon: -117.06894
lat: 38.710322000000005
eave_height_m: 3.9
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002076
anchor:
  lon: -117.06894
  lat: 38.710322000000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b858518369445dc02d6002b7ee5a4340e1d1c6116b445dc0ce8b135fed5a4340b858518369445dc0ee409df2e85a43408fdfdbf467445dc04d158c4aea5a4340b858518369445dc02d6002b7ee5a4340
  bbox:
  - -117.069035
  - 38.710234
  - -117.068845
  - 38.71041
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002076 — Berg, William H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1914-15 one-story rectangular hipped-roof rusticated concrete-block Bungaloid house faces north, broad asphalt hip overhanging eaves simple cornice paired brackets plain frieze, small central gable dormer above facade, shallow hipped full-width facade porch four concrete elephantine posts on block piers plain cornice/frieze, solid-and-void textured block porch wall, two concrete steps; nomination also root cellar west + ice house east (Section 7 + photos viewed; main house modelled, outbuildings flagged not modelled).

## Match decision

Top 1.9m score38.1, 161m2 main house+porch; nearby 50/42m2 candidates likely outbuildings, not merged.
Anchor = footprint ring vertex-mean (-117.06894, 38.710322000000005),
never the NRHP point [-117.06889100299998, 38.71037645900003]. Footprint 161.3 m2,
dist 1.9 m, score 38.1, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.3 m. 1 story; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 84002076 Berg, William H., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Paired eave brackets and solid-and-void block porch wall are simplified; root cellar/ice house outbuildings not modelled (flagged).
footprintProblem: none

## Assessment
Point-near top match, broad hip, central gable dormer and elephantine-post porch correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add paired brackets/plain frieze detail and textured porch wall; keep outbuildings flagged or model separately.
