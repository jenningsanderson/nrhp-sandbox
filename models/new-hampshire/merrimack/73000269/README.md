---
nrhp_ref: 73000269
name: Old Post Office
state: new-hampshire
county: merrimack
city: Concord
address: N. State St., between Capitol and Park St.
gers_id: d548e646-6f5a-4bcb-baf6-9be2781e9e9d
overture_version: 2
status: held
lon: -71.539359817
lat: 43.206634852
eave_height_m: 11.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000269
sculpt: sculpt.py
anchor:
  lon: -71.539359817
  lat: 43.206634852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001800000005e8ad7081e251c07bf5f1d0779a4540bdf0941f82e251c05cbc69447a9a45405d1036e183e251c07bc1a739799a4540dfba078d85e251c0e6bf513c789a4540bc8800f184e251c01d97cc0c769a4540aa4885b185e251c00bd0b69a759a454056197c5086e251c08d32d1d6779a4540cac16c028ce251c04d21a177749a4540fa1a930f8be251c03d940d10719a454000d52e5c8ce251c09db6eb4a709a45408371cba28be251c027028bb26d9a454001f50b1b8ae251c09e8e119a6e9a4540a2934a1d89e251c03ad5100b6b9a4540e07b24ca83e251c086c20c326e9a454045589e5184e251c02610c017709a4540e008f76f83e251c02ccdf79d709a4540e139a5cd82e251c0b06fcc576e9a45403b5a304c81e251c0d3fdf73b6f9a4540b96a436a7fe251c07f6f2e59709a45401870e01f80e251c0a72a23e4729a4540005fc0817fe251c0c5fb1642739a45409b20ea3e80e251c0b22891e9759a4540dcb0b7de80e251c05d0a5927789a454005e8ad7081e251c07bf5f1d0779a4540
  bbox:
  - -71.5398169
  - 43.2063917
  - -71.5390268
  - 43.2068563
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000269 — Old Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Old Post Office (now Legislative Office Building): 2 full stories gray Concord granite, steep hipped slate roof, 8 granite dormers false gables/ball finials, partial 3rd story, east recessed porch 3 flattened Gothic arches on polished columns, arched 1st-story windows, large rectangular courtroom windows above, 3 tall chimneys, 2-story flat-roof 80x65ft addition. Photo 1 viewed.

## Match decision

Identity: confident. Top candidate d548e646 score90 point-in-footprint, name Legislative Office Building = same building renamed; confident. Merged with addition (1880m2).
Chosen GERS `d548e646-6f5a-4bcb-baf6-9be2781e9e9d` v2, score 90.0, dist 0.0 m, area 1880.1 m².
Anchor = footprint ring vertex-mean (-71.539359817, 43.206634852), never the NRHP point [-71.53955112799997, 43.20645531500003].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at 22°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Gothic arches moved off north front to recessed east porch (3 arches, polished columns, entablature, steps); north centre door restored; addition and main ends fenestrated regularly both floors; eight enlarged granite dormers with ball finials.

Heights eave 11.0 m / total 16.5 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 73000269 Old Post Office
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 3/2/2/4/3 = 2.80
Final scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: East recessed Gothic porch is misplaced as arches on north front and addition/ends are blank; model east porch with columns and fenestrate addition/all elevations.
footprintProblem: merged
Gray granite massing, steep hip slate roof, three chimneys and flat-roof addition give broad identity; point-in-footprint confident.
Only seven dormers (eight documented), no false gables/ball finials, dormers undersized; north/south-only openings leave ends and 80x65ft addition blank.
Courtroom/arched window rhythm partial. Detail pass: porch, finials and granite dormer silhouette missing.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Main/addition blocks are still very large merged slabs with sparse bays for their length; densify courtroom/arched rhythm to documented scale.
footprintProblem: merged
Gothic arches moved to a recessed east porch on columns with entablature/steps, north centre door restored, and addition plus main ends fenestrated regularly on both floors.
Eight enlarged dormers present, but finials are cones rather than balls and false-gable detail is generic. Improvement from prior 2.80, no regularity regression.
