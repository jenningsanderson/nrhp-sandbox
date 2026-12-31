---
nrhp_ref: '79000218'
name: Tudor House
state: vermont
county: Bennington
city: Stamford
address: VT 8
gers_id: 5502ce31-f20e-4eee-9fc2-34e578ec43c0
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Palladian gable
  window, Doric pilasters, recessed-porch panels/columns, semi-hexagonal east bay under a swept cross-gable
  and 0.9m sash address the stage-3 discrepancy with turrets/cones and south cross-gable retained; still
  held because the south pavilion and east bay read as largely blank/garbled slabs in the render, recessed
  porches are shadow panels rather than readable recesses, and dormer/cross-gable detail is sparse.
lon: -73.06917665416667
lat: 42.75155875833334
eave_height_m: 8.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000218
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Palladian gable
    window, Doric pilasters, recessed-porch panels/columns, semi-hexagonal east bay under a swept cross-gable
    and 0.9m sash address the stage-3 discrepancy with turrets/cones and south cross-gable retained; still
    held because the south pavilion and east bay read as largely blank/garbled slabs in the render, recessed
    porches are shadow panels rather than readable recesses, and dormer/cross-gable detail is sparse.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: footprint merges turrets, bays, porches and rear ell into one polygon
sculpt: sculpt.py
anchor:
  lon: -73.06917665416667
  lat: 42.75155875833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000007c09ba626b4452c08fd25bf22e604540b1a94e626b4452c0e2d0b6f52e604540ed4ed2576b4452c04796276b2f604540174449ed6a4452c08645fb0e34604540115663096b4452c003c30314346045400b968f496b4452c0bcfc982034604540abe97aa26b4452c0f1b336323460454075ea25216c4452c0cd678a4a34604540287bf07f6c4452c098defe5c346045405d8eb2d96c4452c0cd959c6e346045406f6cd15d6d4452c0d3c89d8834604540fd82ddb06d4452c0df008e9834604540b65db23b6e4452c07af365b33460454068d773886e4452c0f16b7fc2346045401b7f47f96e4452c00fe14ed8346045404a1aed026f4452c092d90f6734604540a334400e6f4452c074da09e53360454080ba81026f4452c0b69b85e233604540df6696a96e4452c0d4e242d433604540aac601aa6e4452c0eb2411d0336045404aecdade6e4452c0340b598231604540746b88e06e4452c0ab55606d316045405008d3e66e4452c06a38c02731604540bb760e0a6f4452c0a6fa84a22f6045407c09ba626b4452c08fd25bf22e604540
  bbox:
  - -73.0692783
  - 42.7514327
  - -73.0690263
  - 42.7516127
publishable: false
---

# 79000218 — Tudor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 3f911b4821c8d8643dffda3575471070), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1900-01 Queen Anne/Colonial Revival house: rectangular box with ridged hipped roof, bay windows, corner turrets with conical roofs, cross gables and dormers, clapboard 2.5 stories on rock-faced granite (Sec.7).
- Central 2.5-story cross-gable pavilion south with Doric pilasters/Palladian gable window/recessed porch; SW and NE 2-story turrets; east swept cross gable with recessed round-arch porch and semi-hexagonal bay.

## Match decision

matched score 90, point-in-footprint on VT 8. Footprint problem: footprint merges turrets, bays, porches and rear ell into one polygon.
Anchor = footprint ring vertex-mean (-73.06917665416667, 42.75155875833334), never the NRHP point.
Eave 8.2m, total 13.0m; Overture height 12.5.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.0, features 3.5, materials_color 3.5,
footprint_fit 3.0). Largest discrepancy: Turrets/cones and south cross-gable read, but the Palladian gable window, Doric pilasters, recessed porches and east swept cross-gable/semi-hexagonal bay are absent or a flat trim slab; windows are uniform oversize 1.05x3.2-3.4m rectangles.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Palladian gable window (arched centre + sidelights) and Doric pilasters/entablature added to the south cross-gable pavilion, recessed-porch shadow panels with columns south and east (round-arch opening east), semi-hexagonal east bay with its own windows under a swept east cross-gable, and uniform oversize windows resized to 0.9m sash.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 3f911b4821c8d8643dffda3575471070). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
