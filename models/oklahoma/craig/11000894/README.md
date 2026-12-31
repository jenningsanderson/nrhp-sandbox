---
nrhp_ref: '11000894'
name: Carselowey House
state: oklahoma
county: craig
city: Vinita
address: 403 N. Gunter
gers_id: 7948d382-fa41-4dbf-99dd-e0eae424fb0f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest house-sized candidate chosen over narrower
  nearest; awaiting independent judge'
lon: -95.15844085
lat: 36.64819877
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000894
sculpt: sculpt.py
anchor:
  lon: -95.15844085
  lat: 36.64819877
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a6c695c423ca57c0a499dd49fa524240c497892224ca57c06fe877abf85242402946f18524ca57c08d8b59e5f8524240465c001a25ca57c011d20957f65242409516896423ca57c0e810dd58f5524240248ff17222ca57c0987b9285f9524240a6c695c423ca57c0a499dd49fa524240
  bbox:
  - -95.1585145
  - 36.6481124
  - -95.1583526
  - 36.6482632
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest house-sized candidate chosen
    over narrower nearest; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000894 — Carselowey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): canted corner bay with windows, articulated NW wing/hip roof, SW side porch, gabled front-porch roof on square columns, paired upper flanks, enlarged dormer + SW dormer (identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

1895 two-and-a-half-story Colonial Revival house, SE facade to N. Gunter, partial-width gable porch on square columns, entry flanked by 1/1 windows, canted corner, paired upper windows, hipped roof with hipped dormers (SE louvered, SW Queen Anne), SW partial porch, NW wing, white wood siding (photos in Text PDF pp.13-16 viewed; Photos PDF not digitized 1924-byte placeholder). Garage/smokehouse not modelled.

## Match decision

Rejected nearest d2a6db69 (7.3m, 81.7m2, 11.9x6.9m too narrow for 2.5-story core+wing, likely outbuilding/neighbour). Chosen 7948d382 score28.5 dist11.5m area135.3m2, 15.1x10.0m in frame, house-sized SW of point; green 135.1m2 at 16.1m NE is farther neighbour/smokehouse side. Identity_held, margin small.
Chosen GERS `7948d382-fa41-4dbf-99dd-e0eae424fb0f` v4, score 28.5, dist 11.5 m,
area 135.3 m², Overture height None, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-95.15844085, 36.64819877), never the NRHP point
(-95.15823131499997, 36.648273532000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -8.1..7.0 m at 70°, v -5.9..4.1 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): canted corner bay with windows, articulated NW wing/hip roof, SW side porch, gabled front-porch roof on square columns, paired upper flanks, enlarged dormer + SW dormer (identity held unchanged).

Heights eave 6.6 m / total 9.4 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 11000894 Carselowey House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity_held (nearest rejected, chosen score 28.5) and canted corner/NW wing/paired upper windows are simplified into a plain rectangular 2.5-story block.
footprintProblem: none
Critique: Hipped roof, dormer, partial porch on columns, chimney and regular 1/1 rhythm present; white siding palette coded but render tan, SW porch and Queen Anne dormer detail thin.
Regression/detail check: Windows regular; dormer/chimney documented, no spurious silhouette.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity_held unchanged; canted corner/NW wing/porches now articulated, footprint fit caps verdict.
footprintProblem: none
