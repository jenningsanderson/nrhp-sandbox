---
nrhp_ref: '11000862'
name: Lawrence, Russell, Farmstead
state: idaho
county: latah
city: Deary
address: 5471 ID 8
gers_id: 748c11fb-67d7-4262-9287-cdf859779fa9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.491005675
lat: 46.799307075
eave_height_m: 4.3
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000862
  shpo_form: https://history.idaho.gov/wp-content/uploads/2018/09/Lawrence_Russell_Farmstead_11000862.pdf
sculpt: sculpt.py
anchor:
  lon: -116.491005675
  lat: 46.799307075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000003cde7dc6d1f5dc0bfe1f4e4506647409e91add36d1f5dc08a1c226e4e664740220670696b1f5dc09654127e4e664740bde13e726b1f5dc060d9bbf55066474003cde7dc6d1f5dc0bfe1f4e450664740
  bbox:
  - -116.4910805
  - 46.7992685
  - -116.4909309
  - 46.7993457
publishable: false
footprint_problem: one-of-several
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

# 11000862 — Lawrence, Russell, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

Farmstead of five contributing buildings: Barn #1 c.1900 24x40ft tall narrow Norwegian barn, steep front-gabled metal roof, red board-and-batten, raised boulder foundation, sliding door, large double hay door in gable, louvered front-gabled cupola, no side windows; Barn #2 gambrel 32x40, Barn #3 monitor-roof dairy 30x34 attached to Barn #1, hog house 10x40, poultry house. Photos 1-14 (SHPO form).

## Match decision

NRHP point ~230m N of farmstead cluster. Chosen footprint 94m2/11.2x8.3m matches Barn #1 documented 12.2x7.3m/89m2 by dimension; other candidates are the remaining barns/hog/poultry houses and merged rows, not modelled. One-of-several: Barn #1 only. Chosen 748c11fb-67d7-4262-9287-cdf859779fa9 v4, score 0.0, dist 260.1 m,
area 93.5 m2. Anchor = footprint ring vertex-mean (-116.491005675, 46.799307075),
never the NRHP point (-116.49280138847286, 46.80137581549616).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 4.3 m / total 8.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.55, 0.16, 0.12, 1], roof [0.58, 0.6, 0.62, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Only Barn #1 of five contributing farmstead buildings, chosen by dimension 260m from NRHP point; raised boulder foundation absent, doors read as glass
footprintProblem: one-of-several
