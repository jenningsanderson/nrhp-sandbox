---
nrhp_ref: '85003032'
name: Clearwater Lodge
state: minnesota
county: cook
city: Grand Marais
address: Off CR 66
gers_id: 581a4352-bbbc-4d8b-b6ee-3589f01d9679
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.38255718
lat: 48.06944291
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003032
sculpt: sculpt.py
anchor:
  lon: -90.38255718
  lat: 48.06944291
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006114a9d57c9856c01fa397ace508484066b73b107e9856c050ebec1ae3084840c0eb33677d9856c05133a48ae20848404fd42d967d9856c04ba47e28e2084840c2b288177a9856c07c629d2adf08484034187ecb779856c0e5be30f4e30848408c2661f07a9856c0a2670ea4e6084840f07508d27b9856c0799274cde40848406114a9d57c9856c01fa397ace5084840
  bbox:
  - -90.3826943
  - 48.0693105
  - -90.3823117
  - 48.0695386
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003032 — Clearwater Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Clearwater Lodge, rectangular 2-storey gable-roof log building about 40x60ft, exposed saddle-notched logs, covered front porch SE elevation, extended shed dormer NE elevation, painted yellow-gold, massive stone fireplace. Photo 1926 facing east viewed: long log lodge, porch, chimneys.

## Match decision

Chosen GERS `581a4352-bbbc-4d8b-b6ee-3589f01d9679` v2, score 54.6, dist 5.0 m,
area 387.1 m², sources OpenStreetMap, Microsoft ML Buildings. score54.6 name-sim Clearwater Historic Lodge dist5m area387m2, identity strong.
Anchor = footprint ring vertex-mean (-90.38255718, 48.06944291), never the NRHP point [-90.38273052899996, 48.06947548900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.4×19.4 m frame (u at 147°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 5.8 m / total 8.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85003032 (mn20j, independent judge, not sculptor)

Scores: 3/2/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: 22.4x19.4m/387m2 footprint is far larger than documented ~40x60ft lodge; log walls read as blank tan clapboard
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Rectangular gable lodge, covered porch, shed dormer and chimneys are right in outline; exposed saddle-notched logs, yellow-gold paint and opening rhythm are not legible. Identity strong by name/distance, footprint oversize.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
