---
nrhp_ref: 82003226
name: Combellack Adobe Row House
state: nevada
county: nye
city: Tonopah
address: Central St.
gers_id: acb8cdf2-4be7-4295-96e9-8a6913a40479
overture_version: 4
status: finished
held_reason: null
lon: -117.22937493333335
lat: 38.0655686
eave_height_m: 3.3
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003226
anchor:
  lon: -117.22937493333335
  lat: 38.0655686
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e96514cbad4e5dc0252f21d56608434053b70e69af4e5dc0d80ddb166508434077ef4d78ae4e5dc0f7a287eb62084340d73f3ed7ad4e5dc0508c2c9963084340e38e37f9ad4e5dc0622530e76308434019ed4cfcac4e5dc0555dd1f764084340e96514cbad4e5dc0252f21d566084340
  bbox:
  - -117.2294562
  - 38.0655188
  - -117.2293082
  - 38.0656382
publishable: true
footprint_problem: reassigned-assumptive
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003226 — Combellack Adobe Row House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Three adjacent one-story rooms, north pair 12x25 ft, south room 15x20 ft, rubble/adobe poured-in-place walls originally plastered, flat roofs hidden by parapets north/south/east, Central Street facade three bays each door+window, double-hung windows, transom over four-panel doors, central doorway enclosed, north doorway gabled canopy + concrete steps.

## Match decision

REASSIGNED by size: top 7e25ccf9 272 m2 merged rejected; chosen acb8cdf2 85 m2 vs documented ~90 m2, 12.3 m assumptive.
Anchor = footprint ring vertex-mean (-117.22937493333335, 38.0655686),
never the NRHP point [-117.22946057999997, 38.06571643600006]. Footprint 85.3 m2,
dist 12.3 m, score 27.7, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.3 m, total 3.8 m. One story adobe, parapet height inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 82003226 Combellack Adobe Row House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Central enclosed doorway and north gabled canopy/concrete steps are weak/detached; parapet-hidden flat roofs read as a plain slab.
footprintProblem: reassigned-assumptive

## Assessment
Three-bay door+window Central St facade, adobe/stucco palette and size-matched trace correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Attach canopy and steps, mark enclosed central bay, define parapets on north/south/east.
