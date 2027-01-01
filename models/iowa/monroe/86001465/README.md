---
nrhp_ref: '86001465'
name: Clark Round Barn
state: iowa
county: Monroe
city: Tyrone
address: CR T7H
gers_id: e4b159c5-579e-456f-b6cc-c59e6f1ee407
status: held
verdict: held
held_reason: "independent re-judge stage-5 below bar (mean 3.22); rectangular wrong-shape footprint for true-round barn; model itself strong"
lon: -92.88069
lat: 40.979376
eave_height_m: 4.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001465
quality:
  verdict: held
  score: 3.22
  mean: 3.22
  scores: {massing_roof: 3.8, openings_bays: 3.3, features: 3.6, materials_color: 3.4, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: wrong-shape
  held_reason: "independent re-judge stage-5 below bar (mean 3.22); rectangular wrong-shape footprint for true-round barn; model itself strong"
  review_status: "independent re-judge stage-5 (not sculptor), 2026-12-31"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.88069
  lat: 40.979376
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000bf60376c5b3857c025404d2d5b7d4440842ee1d05b3857c03543aa285e7d44404694f6065f3857c09b3c65355d7d444082c64ca25e3857c08a39083a5a7d4440bf60376c5b3857c025404d2d5b7d4440
publishable: false
---

# 86001465 - Clark Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, candidate; stage 4 was the judge gate, no model). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos. No generic generator, no photo textures, no Mapillary used. Index/county README not touched. Status **held**, verdict **held**, held pending independent re-judge after the stage-5 fix; scores above are the stage-3 independent judge's, unchanged until re-judged.

## Evidence

True-round Wisconsin/King-type dairy barn, 48 ft diameter, central silo 14 ft diameter 30 ft high, doors on north/south/east/west, cone roof with 4-sided cupola with cone roof, asphalt shingles (replaced cedar early 1960s), original pine vertical-sawed-wood siding. Photo to east (1979): tall cone roof, cupola/silo cap above, dark vertical siding, low wall.

## Match decision / footprintProblem

footprintProblem: **wrong-shape**. Matched GERS `e4b159c5-579e-456f-b6cc-c59e6f1ee407` v4 retained (see Gaps). FOOTPRINTS in sculpt.py carries gersId/version/outline; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows at nomination bay counts.
3. Materials/refinement: bands/cornice/water table, texture and wall colour.
4. Judge gate: independent judge below bar (see JUDGE.md); no geometry change.
5. Stage-5 fix (judge model-side fixes; largest discrepancy is footprint shape, not the model): vertical board-and-batten siding geometry added (skipping door/window angles) and horizontal clapboard texture dropped; cupola roof rebuilt as a true cone over the 4-sided cupola with eave band and corner boards; unevidenced finial removed; cardinal doors given ledges and header trim. Rectangular wrong-shape footprint unchanged — circle still overhangs its short side. Candidate = stage 5.

## Palette / heights

Eave 4.6 m, total 12.0 m (nomination dimensions where given, else photo proportion).

## Gaps

- ML footprint is a rotated 18.5x13.3 m rectangle (area matches 48 ft circle) - wrong-shape for a round barn; cylinder modelled at footprint centre with nomination diameter. Wall height, window count/placement and door sizes not stated; inferred from photo proportions. Silo is internal; only cupola cap modelled externally.
- Independent re-judge of the stage-5 candidate still owed; scores above are the stage-3 independent judge's and do not yet reflect the fix round.

## Re-Judge — stage 5 (independent, 2026-12-31)

Independent re-judge agent (not the sculptor; session 9b845ff4-22ff-4c80-bb98-956ed90c320a), Iowa W3-10. Evidence: `render.png` stage-5 render (candidate.gltf verified byte-identical to `rounds/stage-5.gltf` by sha256) vs NPS nomination text/photos from cache only (no new NPS fetch, no Overpass), README/JUDGE.md stage-3 scores and stage-5 fix description. No sculpt edits made by judge.

Scores (massing_roof / openings_bays / features / materials_color / footprint_fit): 3.8 / 3.3 / 3.6 / 3.4 / 2.0 — mean 3.22. Pass bar mean ≥3.5, none <3, footprint_fit ≥3: **FAIL — held, ships with quality noted, publishable false**. footprint_problem: wrong-shape.

Stage-5 fix verified: vertical board-and-batten siding (clapboard texture dropped), true cone cupola roof over 4-sided cupola with eave band/corner boards, unevidenced finial removed, cardinal doors with ledges/header trim. Regression/detail: 48 ft cylinder, tall cone roof and cupola match 1979 photo/text, openings regular around circumference, no regression. Dark vertical siding plausible. Footprint remains rotated 18.5x13.3 m rectangle; circle overhangs short side, fit 2.0/wrong-shape — a matching defect, not a sculpt defect. Largest discrepancy: footprint shape. Next: rematch/replace footprint with round/segmented outline; no further sculpt round needed before that.
