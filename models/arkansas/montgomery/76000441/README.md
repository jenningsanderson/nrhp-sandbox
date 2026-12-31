---
nrhp_ref: '76000441'
name: Montgomery County Courthouse
state: arkansas
county: montgomery
city: Mount Ida
address: Court Sq.
gers_id: 9740c114-b7ed-40e1-a2f0-147b3e5f9406
overture_version: 4
status: finished
held_reason: null
lon: -93.63240323
lat: 34.55786595
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000441
sculpt: sculpt.py
anchor:
  lon: -93.63240323
  lat: 34.55786595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d3beb9bf7a6857c07cb031546a4741403e2df5e27a6857c0d2787d416647414058923cd7776857c0d21c59f96547414022c495b3776857c07c540d0c6a474140d3beb9bf7a6857c07cb031546a474140
  bbox:
  - -93.6325004
  - 34.5577995
  - -93.632306
  - 34.5579324
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000441 — Montgomery County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Montgomery County Courthouse (1923, Clyde A. Ferrel): two-story rectangular fieldstone (random pattern) building on court square, classical/rustic blend, south entrance dominated by pediment on two large pier-like stone pilasters, tympanum imbricated shingling + central oculus/oriel window, hipped (truncated) roof, regular window arrangement, double entranceway with transom, small rear bay originally; 1975 one-story annex attached (excluded - separate wrapping footprint). Section 7 read; B&W photos viewed (south front, side chimneys).

## Match decision

Chosen GERS `9740c114-b7ed-40e1-a2f0-147b3e5f9406` v4, score 35.3, dist 4.7 m,
area 235.0 m², sources Microsoft ML Buildings.
score 35.3, dist 4.7 m, area 235.0 m2, margin 7.6; 17.1x13.8 m squarish block = 1923 courthouse; 1004.6 m2 wrapping neighbour rejected as 1975 annex (identity by size/form, annex excluded).
Anchor = footprint ring vertex-mean (-93.63240323, 34.55786595), never the NRHP point
(-93.63239666499999, 34.557970424000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.1×13.8 m frame (u at -3.2°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 7.4 m / total 10.2 m from nomination form and photo
proportion. Palette wall [0.58, 0.52, 0.44, 1], roof [0.45, 0.43, 0.4, 1], accent [0.32, 0.28, 0.22, 1], texture ashlar.
Gaps/inference: Annex excluded; oculus/oriel simplified to disc; stone colour inferred. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 76000441 Montgomery County Courthouse

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: fieldstone random pattern is generic ashlar and the truncated hip/oculus-oriel are simplified to a hip and disc
footprintProblem: none

Identity: confident by size/form: score 35.3, wrapping annex footprint rejected, 9740c114-b7ed-40e1-a2f0-147b3e5f9406.

Critique: Two-storey stone block, hipped roof, south pediment on pier-like pilasters with oculus disc, double entrance, regular two-storey windows, side chimneys and steps match Section 7/photos; 1975 annex correctly excluded. Regression/detail: window rhythm regular, pediment/oculus silhouette correct, no invented dormers/signage.
