---
nrhp_ref: '83002086'
name: Moore-Settle House
state: oklahoma
county: garvin
city: Wynnewood
address: 508 E. Cherokee St.
gers_id: 84d920bb-ae27-40b4-a325-44d5f949f32b
overture_version: 4
status: finished
held_reason: null
lon: -97.1643496
lat: 34.64293532
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002086
sculpt: sculpt.py
anchor:
  lon: -97.1643496
  lat: 34.64293532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000da5c9088844a58c04f7a3ab24d524140a4d3049b844a58c067fe87aa4e524140620c512a864a58c09626005a4e5241407a200d02864a58c02c34c63d4c524140f10ef0a4854a58c0f7aa3a504c5241406e5ee685854a58c0457cccac4a5241406fa69df5844a58c09ead28ca4a5241407b9972cf844a58c08dec4acb485241401633c2db834a58c0db13c9fc485241404bea5fed834a58c063dd2eea49524140cf58ea0f834a58c03387a4164a5241402ed45059834a58c0c01b77ef4d524140da5c9088844a58c04f7a3ab24d524140
  bbox:
  - -97.1644388
  - 34.6428465
  - -97.1642494
  - 34.6430257
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002086 — Moore-Settle House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1899 Victorian frame house, steep pitched wood-shingle roofs, turret room from third/attic floor with conical roof, second-floor balcony with shed roof, first-floor entry stair shelter curved eaves, dentil mouldings, brackets, Doric columns, turned balcony posts, wraparound porch, 1904 rear addition. Photos 1-4 viewed.

## Match decision

Chosen GERS `84d920bb-ae27-40b4-a325-44d5f949f32b` v4, score 37.1, dist 2.9 m,
area 217.6 m², sources Microsoft ML Buildings. score37.1 dist2.9, 218m2 irregular house footprint, margin 25.8; confident.
Anchor = footprint ring vertex-mean (-97.16434960, 34.64293532), never the NRHP point
(-97.16426649499994, 34.64285087500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 6.4 m / total 10.6 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3.5/3/3.5/3/4 = 3.40; Verdict: HELD.
Largest discrepancy: massing boxy vs photo: turret/balcony present but steep cross-gables, dentils/brackets and wraparound porch rhythm simplified, windows sparse.
Fix: Dentil/bracket rows front+east, thicker cornice band, east wraparound porch roof/columns/rail completed, balcony shed roof with turned posts, windows enlarged on front/sides, turret windows both visible faces. No dormers invented.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 83002086 Moore-Settle House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: massing boxy vs photo: turret/balcony present but steep cross-gables, dentils/brackets and wraparound porch rhythm simplified, windows sparse.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Turret conical roof, second-floor balcony, porch and irregular footprint fit; palette plausible. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: turret is a turret not spire; brackets/dentils thin, windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: cross-gable/porch/balcony rhythm improved; dentil detail simplified.
footprintProblem: none
