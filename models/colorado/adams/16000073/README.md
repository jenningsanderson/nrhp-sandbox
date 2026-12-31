---
nrhp_ref: 16000073
name: Colorado Sanitary Canning Factory
state: colorado
county: adams
city: Brighton
address: 224 N. Main St.
gers_id: 16dc2d3d-a940-4ee1-930b-15b9b7c47a5a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.82022505
lat: 39.9901724
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000073
sculpt: sculpt.py
anchor:
  lon: -104.82022505
  lat: 39.9901724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af58688c7b345ac025c1655fc3fe434006a9caad7f345ac000416fe0c4fe43406435029681345ac0b9a5d590b8fe43400de59f747d345ac0de25cc0fb7fe4340af58688c7b345ac025c1655fc3fe4340
  bbox:
  - -104.8204093
  - 39.9899616
  - -104.8200408
  - 39.9903832
publishable: false
footprint_problem: assumptive
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 16000073 — Colorado Sanitary Canning Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (47pp photos embedded; Photos placeholder))

Massive two-story ornamental concrete-block factory, Early Twentieth Century Commercial, long west facade to North Main Street: 120 ft two-story 1908 section plus 20 ft one-story south shed section. Rock-faced/panel-faced/plain block, silver paint over greyish-tan, concrete coping. West first story eight tall evenly spaced fixed four-light windows concrete sills/lintels, second story roughly square windows, raised concrete foundation horizontal openings.

## Match decision

ASSUMPTIVE nearest just below threshold: score 33.4 at 6.6 m, margin 10.9; footprint 42.8 m matches 140 ft west wall, current-use name Tacos Los Vaqueros in same building. Flagged.
Chosen GERS `16dc2d3d-a940-4ee1-930b-15b9b7c47a5a` v2, score 33.4, dist 6.6 m,
area 948 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.653477191925049.
Anchor = footprint ring vertex-mean (-104.82022505, 39.9901724), never the NRHP point [-104.82002125899999, 39.99014319100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.8×22.1 m block (u at 76.6°, front N), long 2-story flat-roof factory block.
2. Openings/features: eight tall west windows, square upper row, side rows.
3. Refinement: coping/foundation bands, south one-story step.

Heights eave 8.0 m / total 8.8 m — Eave 8.0m/total 8.8m; Overture 5.65m low for massive 2-story.
Gaps/inference: Rear shed/metal projections simplified. Mapillary not used.

## Judge reviews

# Independent judge — adams/16000073

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Ornamental concrete-block texture/coping generic; rear shed projections simplified.
footprintProblem: assumptive near-threshold
Pass bar: mean>=3.5, no category<3, footprint>=3.
