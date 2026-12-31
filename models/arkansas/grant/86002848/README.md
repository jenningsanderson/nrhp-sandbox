---
nrhp_ref: '86002848'
name: Butler, Dr. John L., House
state: arkansas
county: grant
city: Sheridan
address: 313 Oak St.
gers_id: 51c3976d-c94c-4f60-8a4d-6bb85ff864d9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.40178119
lat: 34.30985885
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002848
sculpt: sculpt.py
anchor:
  lon: -92.40178119
  lat: 34.30985885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006ecfe27bb51957c0ae563728ab274140844a5cc7b81957c0ba601514ab274140d12cbfc2b81957c07aed88f9a82741405ab741edb71957c0f76a91fea827414066d828ebb71957c08ce8e802a827414009f368f4b41957c0c29f8614a827414026512ff8b41957c0e5130dada92741401ad18778b51957c026d588aaa92741406ecfe27bb51957c0ae563728ab274140
  bbox:
  - -92.401903
  - 34.3098148
  - -92.4016696
  - 34.3099108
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

# 86002848 — Butler, Dr. John L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; photos viewed in Text PDF; Photos PDF placeholder/not digitized separately)

One-story Colonial Revival frame cottage, narrow weatherboard, high brick foundation, composition-shingled hipped roof with transverse gables, eight-pane casements in pediments, SE front gable projection with oval leaded-glass window flanked by keystones, L-shaped porch on Doric columns with brick pier bases and square brick corner columns, three brick chimneys, six-over-six double-hung windows, walnut entry door with leaded transom/sidelights, rear sleeping porch. Photo viewed from northeast (Text PDF p.9): oval gable window, focal triple window, flat porch roof on columns, hip roof, chimneys.

## Match decision

Chosen GERS `51c3976d-c94c-4f60-8a4d-6bb85ff864d9` v4, score 90.0, dist 0.0 m,
area 192.3 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 192.3m2, margin 65.5 over next candidate; L-shaped footprint fits main block + SE projection + porch wrap. Identity confident.
Anchor = footprint ring vertex-mean (-92.40178119, 34.30985885), never the NRHP point
(-92.40176730299999, 34.30981963700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0.0°), roof form per nomination.
2. Openings/features: bay rhythm, doors/windows/porch per Section 7/photos.
3. Refinement: columns/piers, chimneys, bands, steps as documented.

Heights eave 3.6 m / total 5.8 m from nomination/photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.32, 0.3, 0.3, 1], accent [0.25, 0.28, 0.32, 1], texture weatherboard.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 86002848 Butler, Dr. John L., House (arkansas/grant)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: dark floating foundation/porch ring around the house and weak transverse gables versus hipped roof with pedimented casements in photo
footprintProblem: none

One-storey Colonial Revival cottage, SE gable projection with oval window, L-porch, three chimneys, white weatherboard and point-in L footprint are present. But the base ring reads as a detached frame (regression), porch Doric columns/brick piers and triple focal window are understated, and side/rear openings are sparse.

Regression/detail: oval gable window present (good detail); chimneys present; floating ring is complexity without evidence; window regularity only partial.
