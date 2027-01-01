---
nrhp_ref: '77000770'
name: Appleton City Hall
state: minnesota
county: swift
city: Appleton
address: 23 S. Miles St.
gers_id: 21beea33-27da-4b1a-bce5-1ceb41cf9d4b
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: 1908m2 merged block, east sub-rectangle'
lon: -96.01942227
lat: 45.19975883
eave_height_m: 9.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000770
sculpt: sculpt.py
anchor:
  lon: -96.01942227
  lat: 45.19975883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000f95ae1a73b0158c09477c4d78d994640850b7904370158c0ed7a0ed18d9946403d2e05ff360158c0254795bc959946400bdddbe33b0158c0cb434bc3959946406afc1de53b0158c07346393d9499464010c589543d0158c09cc5e63e949946407b05b3533d0158c0bf396dd7959946405ef81cb3470158c0cb715de7959946407c56e3b6470158c00fbb4ad29099464043ddac66420158c0d4febdca9099464097db076a420158c02f42c2418c9946409fad83833d0158c0f485353a8c9946404caf28803d0158c00912802491994640057cc8a53b0158c04bd3fb2191994640f95ae1a73b0158c09477c4d78d994640
  bbox:
  - -96.0200021
  - 45.1995919
  - -96.0189817
  - 45.1998872
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: 1908m2 merged block, east sub-rectangle'
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000770 — Appleton City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1895 two-story Richardsonian city hall, red brick, granite/concrete foundation, three-story corner tower with main entrance, arched entryways, gables capped with stone coping, stone lintels/sills, hipped roof on heavy timber trusses, auditorium second floor. Photo shows long front facade, central gable, tower at one end, arched ground openings. Photos viewed.

## Match decision

Chosen GERS `21beea33-27da-4b1a-bce5-1ceb41cf9d4b` v1, score 90.0, dist 0.0 m,
area 1908.1 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge; identity_held: point-in-footprint but 1908m2 footprint is merged block; city hall modelled in east sub-rectangle containing NRHP point, west annexes excluded. Anchor = footprint ring vertex-mean (-96.01942227, 45.19975883), never the NRHP point [-96.01915097599999, 45.19982435400004].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u 11..34, v -13..13 m at 0°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.52, 0.3, 0.24, 1], roof [0.28, 0.26, 0.26, 1], accent [0.8, 0.74, 0.62, 1], texture brick.
Heights eave 9.0 m / total 16.5 m. Eave 9m, tower total 16.8m from two-story+auditorium form and photo; Overture height 4.9m is merged-block artifact, not used.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 77000770 Appleton City Hall

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 2.5/3.0/3.0/3.5/2.0 = 2.8
Verdict: HELD
Largest discrepancy: city hall is modelled as a deep 23x26 m block carved from a 1908.1 m2 merged-block footprint, far deeper than the long narrow street facade in the photo
footprintProblem: one-of-several

Massing/roof: two-story Richardsonian block, hipped roof, central gable and three-story corner tower with pyramidal cap are recognisable, but depth makes it read as a square block. Openings/bays: arched ground openings, tall upper windows, tower entrance and central-gable window follow the photo; side/rear rows are generic invention. Features: stone bands, tower band, steps and chimneys present; stone coping/lintels simplified. Materials/color: red brick with pale stone trim and dark roof correct. Footprint fit: point-in-footprint (score 90) but the footprint is a merged block and the east sub-rectangle containing the NRHP point is an inferred subdivision, west annexes excluded.

Regression/detail check: stage-3 bands/chimneys/steps keep openings regular; tower cap is a pyramid roof (not a spire/statue), no dormers invented.
