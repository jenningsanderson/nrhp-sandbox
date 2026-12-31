---
nrhp_ref: '85003069'
name: Reeves-Melson House
state: arkansas
county: montgomery
city: Bonnerdale
address: SE of Montgomery adjacent to branch of Mazarn Creek
gers_id: b21169ec-20e5-4b40-b1fd-922f1c7dd933
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.41045363
lat: 34.4360171
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003069
sculpt: sculpt.py
anchor:
  lon: -93.41045363
  lat: 34.4360171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca3e7e25465a57c0ad174339d1374140ade3535b455a57c07fd360bfcc3741407804dc98435a57c07fe7cd97cd37414060bf7163445a57c0ac2bb011d2374140ca3e7e25465a57c0ad174339d1374140
  bbox:
  - -93.4105314
  - 34.4359359
  - -93.4103758
  - 34.4360983
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003069 — Reeves-Melson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Reeves-Melson House (c.1882 log pen + c.1888 frame pen, dogtrot): facing west on stone piers, gable tin roof (replaced wood shake 1940) slope extending west as porch roof over full facade, turned porch posts (not original); north log pen 18x16 ft hewn pine dovetail, centred batten door + 4/4 window north of door, exterior gable-end (north) chimney; south frame/weatherboard pen 18x16 ft, two symmetrical 4/4 windows, south gable 4/4 window, former exterior stone chimney dismantled 1940s; open central hall with stair; rear (east) lean-to additions to both pens (frame + vertical plank kitchen). Section 7 read; B&W photos viewed (west front, north stone chimney).

## Match decision

Chosen GERS `b21169ec-20e5-4b40-b1fd-922f1c7dd933` v4, score 90.0, dist 0.0 m,
area 161.5 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, area 161.5 m2, margin 90; footprint includes pens+hall+lean-tos. Identity confident.
Anchor = footprint ring vertex-mean (-93.41045363, 34.43601710), never the NRHP point
(-93.41046941299999, 34.43599384300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×15.8 m frame (u at 16.4°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 3.4 m / total 5.8 m from nomination form and photo
proportion. Palette wall [0.66, 0.56, 0.44, 1], roof [0.6, 0.58, 0.54, 1], accent [0.4, 0.34, 0.26, 1], texture clapboard.
Gaps/inference: Log vs frame pen texture distinction simplified to palette bands; lean-to split approximate. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 85003069 Reeves-Melson House

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: west porch columns/deck have no extending porch roof slope, and the east lean-tos are one solid block with a zigzag shed roof rather than separate pen additions
footprintProblem: complex

Identity: definite point-in-footprint score 90, footprint includes pens+hall+lean-tos, b21169ec-20e5-4b40-b1fd-922f1c7dd933.

Critique: Two pens with open central hall, gable tin roof, west porch, north log-pen door/window, south frame-pen windows, north exterior stone chimney and log chink band convey the dogtrot. Log vs frame texture distinction is weak and rear lean-to split approximate. Regression/detail: openings sparse/regular, single chimney correct (south chimney dismantled, correctly absent), no invented dormers/signage.
