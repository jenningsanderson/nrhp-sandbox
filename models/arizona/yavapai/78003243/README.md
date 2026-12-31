---
nrhp_ref: '78003243'
name: Morrison House
state: arizona
county: yavapai
city: Prescott
address: 300 S. Marina
gers_id: 93d0f56d-74fe-4450-8f06-476a21793aad
overture_version: 2
status: held
held_reason: 'identity_held: dist 28.9m exceeds 25m rule, chosen on 45ft-square dimension
  + correct side'
lon: -112.467755
lat: 34.5376868
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003243
sculpt: sculpt.py
anchor:
  lon: -112.467755
  lat: 34.5376868
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1304855ee1d5cc06f35a1ffd444414079509a17f11d5cc0223c35f2d44441403d940d10f11d5cc03c48f4d7d0444140b674bb4dee1d5cc0894160e5d0444140f1304855ee1d5cc06f35a1ffd4444140
  bbox:
  - -112.4678401
  - 34.5376234
  - -112.4676699
  - 34.5377502
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: dist 28.9m exceeds 25m rule, chosen on 45ft-square
    dimension + correct side'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003243 — Morrison House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1902 Queen Anne derivation, two-story frame approx 45ft square, asymmetrical massing hinging about round corner turret, gabled+hipped roofs, shingles in upper turret level and front gable, windows grouped in sets of two/three forming horizontal bands. Photo viewed, partly tree-obscured: porch/balcony, grouped windows. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 93d0f56d (score 11.1, dist 28.9m, area 213.7m2, bbox 14.0x15.6m vs 45ft square=13.7x13.7m plus turret/porch, west side S Marina = even 300, Overture height 5.57m). East candidate c6f02340 rejected wrong side of Marina. Dist exceeds 25m assumptive rule; dimension/side/height convergence, identity_held flagged prominently. Chosen GERS `93d0f56d-74fe-4450-8f06-476a21793aad` v2, score 11.1, dist 28.9 m, area 213.7 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate c6f02340-d8f1-44c5-b397-049e4fb8d51a score 10.6 dist 29.4m area 212.5m2.
Anchor = footprint ring vertex-mean (-112.46775500, 34.53768680), never the NRHP point (-112.46743679899998, 34.53792390500007).
Frame W=14.02 m (front) x D=15.61 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.9, 0.86, 0.79, 1] ROOF=[0.3, 0.28, 0.27, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.2 m / total 9.4 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

## Judge reviews

# Judge — 78003243 Morrison House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: second-story porch/balcony and grouped horizontal-band windows are simplified; shingled turret upper level not distinct
footprintProblem: none

## Critique
Nomination/photo: 2-story ~45ft square, asymmetrical hinging on round corner turret, gabled+hipped roofs, shingles in upper turret and front gable, windows grouped in twos/threes as horizontal bands; photo partly tree-obscured with porch/balcony. Render delivers round conical turret, front gable, porch and regular grouped-ish openings at the right scale; balcony and band grouping are simplified and side wall sparse. Footprint bbox 14.0x15.6m matches 45ft square + turret/porch, but dist 28.9m exceeds the assumptive rule and identity_held, capping footprint at 3.

## Regression / detail check
Turret/gable silhouette matches; windows regular. No invented chimney/dormers beyond evidence.
