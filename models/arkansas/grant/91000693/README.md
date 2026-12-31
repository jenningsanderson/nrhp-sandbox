---
nrhp_ref: '91000693'
name: Oak Grove School
state: arkansas
county: grant
city: Oak Grove Community
address: US 270, 6 mi. E of Sheridan
gers_id: fd672ccb-b62b-4a2d-82c1-65dc23c8a453
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.28109935
lat: 34.31595495
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000693.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000693.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000693
sculpt: sculpt.py
anchor:
  lon: -92.28109935
  lat: 34.31595495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000036ebe7a8fe1157c0d05be10275284140777bb548ff1157c0bc4b981f6e2841406dab5967fc1157c092e68f696d2841402c1b8cc7fb1157c0a7f6d84c7428414036ebe7a8fe1157c0d05be10275284140
  bbox:
  - -92.2812063
  - 34.315839
  - -92.2809924
  - 34.3160709
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000693 — Oak Grove School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; photos viewed in Text PDF; Photos PDF placeholder/not digitized separately)

Single-story four-room WPA schoolhouse 1938, rectangular plan, continuous concrete foundation, novelty-sided wood-frame walls, composition-shingled gable-on-hipped roof, exposed rafters (Craftsman), two central interior chimneys, northern central projecting gable porch on two square columns over raised concrete platform with two doors/six-pane transoms and no north windows, eastern four sets of tripled nine-over-nine double-hung windows, western projecting gable porch with double doors/twelve-pane transom. Photo viewed from northwest (Text PDF p.14): gable-on-hip roof, projecting porch, triple windows, rafter tails.

## Match decision

Chosen GERS `fd672ccb-b62b-4a2d-82c1-65dc23c8a453` v4, score 36.8, dist 3.2 m,
area 384.0 m², sources Microsoft ML Buildings. score 36.8 (>=34), dist 3.2m, area 384.0m2, margin 36.8 over next candidate; 16.4x23.6m rectangle fits four-room schoolhouse. Identity confident.
Anchor = footprint ring vertex-mean (-92.28109935, 34.31595495), never the NRHP point
(-92.28097040599994, 34.31597919200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -8.7°), roof form per nomination.
2. Openings/features: bay rhythm, doors/windows/porch per Section 7/photos.
3. Refinement: columns/piers, chimneys, bands, steps as documented.

Heights eave 3.8 m / total 6.0 m from nomination/photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.38, 0.36, 0.34, 1], accent [0.55, 0.52, 0.48, 1], texture novelty siding.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 91000693 Oak Grove School (arkansas/grant)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: eastern four sets of tripled 9/9 windows and the two projecting gable porches are undersized/token
footprintProblem: none

Rectangular WPA schoolhouse with gable-on-hip roof, white novelty siding, two interior chimneys and north/west porches on columns matches outline and photo in kind; footprint rectangle fits. Porch projections and triple-window rhythm — the identity features — are too small to read, and exposed rafter tails are absent.

Regression/detail: window groups irregular/sparse versus documented triples; chimneys (2) present but tiny; porch silhouette weak, no signage invented.
