---
nrhp_ref: '99001249'
name: Koon House
state: arkansas
county: grant
city: Sheridan
address: Jct. of AR 167 and Cty Rd. 523
gers_id: f49f1fb4-4add-471e-81e8-906b82219cf9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.39951887
lat: 34.27463762
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001249
sculpt: sculpt.py
anchor:
  lon: -92.39951887
  lat: 34.27463762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006e4dba2d911957c02e8d5f78252341403fc91d36911957c03fc4060b27234140c2db8310901957c0e0bbcd1b2723414063d34a21901957c06ee00ed42923414056d7a19a921957c05c751daa292341409d9d0c8e921957c010406a132723414002637d03931957c03fc4060b2723414032e719fb921957c0bd19355f252341406e4dba2d911957c02e8d5f7825234140
  bbox:
  - -92.399598
  - 34.274578
  - -92.399418
  - 34.274714
publishable: false
footprint_problem: complex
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

# 99001249 — Koon House #1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; photos viewed in Text PDF; Photos PDF placeholder/not digitized separately)

Koon House #1: single-story gable-roof vertical-log residence, irregular plan, small gabled porch projecting from eastern/front elevation, non-historic carport and storage shed added to southern elevation, no extant chimneys, cast concrete piers, asphalt shingle roof, pair of large one-over-one windows in recessed porch back wall and pair in projecting wall, single-leaf doors in porch north wall and eastern wall of larger rear gabled section, northern elevation two pairs of large one-over-one windows plus smaller pair toward rear. Photo viewed from east (Text PDF p.11): flat carport/storage block south, gable house behind, porch columns.

## Match decision

Chosen GERS `f49f1fb4-4add-471e-81e8-906b82219cf9` v4, score 39.0, dist 1.0 m,
area 182.0 m², sources Microsoft ML Buildings. score 39.0 (>=34), dist 1.0m, area 182.0m2, margin 39.0; oversize vs log house alone because footprint includes southern carport/storage addition documented in nomination/photo - complex flag, house modelled as main mass.
Anchor = footprint ring vertex-mean (-92.39951887, 34.27463762), never the NRHP point
(-92.39940899799996, 34.274681169000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0.0°), roof form per nomination.
2. Openings/features: bay rhythm, doors/windows/porch per Section 7/photos.
3. Refinement: columns/piers, chimneys, bands, steps as documented.

Heights eave 2.9 m / total 4.6 m from nomination/photo proportion.
Palette wall [0.62, 0.52, 0.4, 1], roof [0.3, 0.28, 0.27, 1], accent [0.55, 0.53, 0.5, 1], texture vertical log.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 99001249 Koon House #1 (arkansas/grant)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: footprint/model include non-historic southern carport/storage block, diluting the log house; northern paired 1/1 window rhythm is sparse
footprintProblem: complex

Gable-roof vertical-log house with small eastern gabled porch, porch columns, no chimneys (correct) and southern carport/storage mass matches photo/Section 7 in kind. Recessed-porch window pairs and northern elevation pairs are token, and the complex footprint makes house vs addition boundary unclear.

Regression/detail: openings sparse/irregular versus documented pairs; correctly no chimney/dormer invented; carport silhouette present but over-weighted.
