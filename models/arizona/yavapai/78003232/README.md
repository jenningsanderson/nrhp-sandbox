---
nrhp_ref: '78003232'
name: Hawkins House
state: arizona
county: yavapai
city: Prescott
address: 122 S. Mt. Vernon
gers_id: b1c414e1-7e26-4d78-bf96-9800ed3c66e3
overture_version: 1
status: held
held_reason: 'identity_held: nearest GERS claimed by Burmister 116, next-south footprint
  chosen to avoid duplicate'
lon: -112.4635036
lat: 34.54131585
eave_height_m: 6.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003232
sculpt: sculpt.py
anchor:
  lon: -112.4635036
  lat: 34.54131585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ecca1fba81d5cc09ffb17ad48454140984b4ffda81d5cc0bc500a044b45414097fd5f1aab1d5cc0d492d8ff4a4541406d7eb218ab1d5cc0b73de6a8484541406ecca1fba81d5cc09ffb17ad48454140
  bbox:
  - -112.4635683
  - 34.5412799
  - -112.4634389
  - 34.5413518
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
  held_reason: 'identity_held: nearest GERS claimed by Burmister 116, next-south footprint
    chosen to avoid duplicate'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003232 — Hawkins House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1895 Queen Anne derivation, 2.5-story wood frame fairly symmetrical, rectangular plan long axis perpendicular to street except two window bays terminating in short gables intersecting single large gabled form running length of house, front gable Palladian window and curved eave overhang, clapboard lower, small classical porch detailing. Photo viewed: steep front gable, arched Palladian window, full porch. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen b1c414e1 (score 26.4, dist 13.6m, area 93.4m2, 8.0m front x 11.9m deep long-axis-perpendicular, west side S Mt Vernon = even 122). Nearest e15724dd NOT used: Burmister/Timerhoff 116 S Mt Vernon (78003219, other tranche) already sculpted that GERS as a 30x50ft match; duplicate non-merged footprint avoided by taking next house south in address order (116=e15724dd, 122=b1c414e1). North candidate 51f30b86 long-axis-parallel rejected. identity_held, coordinator to confirm Burmister/Hawkins ordering. Chosen GERS `b1c414e1-7e26-4d78-bf96-9800ed3c66e3` v1, score 26.4, dist 13.6 m, area 93.4 m², sources OpenStreetMap. Next candidate e15724dd-0330-44c7-b0fe-9b41571038c8 score 28.0 dist 12.0m area 116.4m2.
Anchor = footprint ring vertex-mean (-112.46350360, 34.54131585), never the NRHP point (-112.46329227299998, 34.541370305000044).
Frame W=7.95 m (front) x D=11.87 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.92, 0.9, 0.84, 1] ROOF=[0.4, 0.34, 0.29, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.5 m / total 10.0 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

## Judge reviews

# Judge — 78003232 Hawkins House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: front Palladian window renders as a plain triangular window and the curved eave overhang is missing
footprintProblem: none

## Critique
Nomination/photo: 2.5-story, long axis perpendicular to street, two window bays ending in short gables intersecting the main gable, front Palladian window, curved overhang, clapboard, small classical porch; photo shows steep front gable and full porch. Render captures steep gable, porch with columns/rail and regular two-story openings at plausible scale (8.0x11.9m). Side bay-gables and Palladian arch are only approximated. Identity_held next-south footprint to avoid Burmister duplicate caps footprint at 3.

## Regression / detail check
Porch/gable silhouette correct; no invented dormers/chimney. Window shapes regular except the Palladian simplification noted above.
