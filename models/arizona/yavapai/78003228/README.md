---
nrhp_ref: '78003228'
name: Fisher/Goldwater House
state: arizona
county: yavapai
city: Prescott
address: 240 S. Cortez
gers_id: 9fe6854e-ecc7-4932-be1f-2fe4d1989db9
overture_version: 2
status: held
held_reason: 'identity_held: nearest rejected as merged, dimension-matching footprint
  chosen'
lon: -112.46909395
lat: 34.5390748
eave_height_m: 6.8
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003228
sculpt: sculpt.py
anchor:
  lon: -112.46909395
  lat: 34.5390748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006fd4af19051e5cc041310d1e01454140cef3f11a051e5cc0bdf0941f02454140a9e38cbc071e5cc0ed743117024541402c6684b7071e5cc037058df4fd4441404b187211041e5cc05a7f4b00fe44414033d6a315041e5cc0942f6821014541406fd4af19051e5cc041310d1e01454140
  bbox:
  - -112.4692222
  - 34.5390001
  - -112.4689983
  - 34.5391273
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: nearest rejected as merged, dimension-matching footprint
    chosen'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003228 — Fisher/Goldwater House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1894 Queen Anne, large 2.5-story wood frame, asymmetrical, ~45ft wide x 60ft deep, complex hip/gable/conical roof, corner tower, bay windows, dormers, clapboard both stories, shingles in gable ends, string course/overhang at each floor, diamond panes second story, later aluminum siding. Photos PDF viewed (front/side from SE). Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 9fe6854e (score 24.9, dist 15.1m, area 265.5m2, front 14.1m=46ft x depth 20.5m incl porch/tower, west side S Cortez = even 240). Nearest f8ba55fb rejected: 476m2, 26m frontage, merged funeral-home-scale block north. identity_held dimension-convergence reassignment. Chosen GERS `9fe6854e-ecc7-4932-be1f-2fe4d1989db9` v2, score 24.9, dist 15.1 m, area 265.5 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate f8ba55fb-aba7-4579-b780-b81e528f04af score 28.4 dist 11.6m area 476.3m2.
Anchor = footprint ring vertex-mean (-112.46909395, 34.53907480), never the NRHP point (-112.46885041299998, 34.53915600000005).
Frame W=14.06 m (front) x D=20.53 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.88, 0.84, 0.76, 1] ROOF=[0.38, 0.3, 0.24, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.8 m / total 10.5 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

## Judge reviews

# Judge — 78003228 Fisher/Goldwater House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3.5/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: side/rear elevations are sparse and floor string-courses/overhangs are weak
footprintProblem: none

## Critique
Nomination: 2.5-story Queen Anne, ~45x60ft, complex hip/gable/conical roof, corner tower, bay windows, dormers, clapboard + shingled gables, string course per floor, diamond panes upstairs. Render delivers the conical corner turret, porch, dormer and layered hip/gable roof at the right scale; front openings are regular. Deductions: side wall largely blank in opposite view, string courses/diamond panes not legible. Footprint 14.1m front matches 45ft but identity_held reassignment (nearest rejected as merged) caps footprint at 3.

## Regression / detail check
Bay/turret/dormer silhouette matches evidence; windows stay regular. No complexity without evidence; fix should add string-course lines, not new masses.
