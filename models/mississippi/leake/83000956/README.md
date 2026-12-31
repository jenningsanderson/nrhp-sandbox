---
nrhp_ref: '83000956'
name: U.S. Post Office, Carthage
state: mississippi
county: leake
city: Carthage
address: 201 N. Pearl St.
gers_id: 1dc04cc0-ba8c-4bae-bbd4-28837733d318
overture_version: 4
status: finished
held_reason: null
lon: -89.5348
lat: 32.737892724999995
eave_height_m: 5.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000956.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000956.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000956
sculpt: sculpt.py
anchor:
  lon: -89.5348
  lat: 32.737892724999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a3842ab386256c043e1b375705e4040d7039c94386256c0582547f0755e4040c4ba4ca83b6256c058535914765e404076eff2be3b6256c0af4fef98705e40408a3842ab386256c043e1b375705e4040
  bbox:
  - -89.5348966
  - 32.737807
  - -89.5347034
  - 32.7379785
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000956 — U.S. Post Office, Carthage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1939 brick Colonial Revival/Art Deco post office, 1 story over raised basement with areaway, granite steps, limestone frieze/cornice, hipped slate roof over lobby and flat roof over work area, square cupola over central bay (Section 7).
- Main facade 5 bays window-window-door-window-window, triple-hung 6/6/6 windows, recessed bays, eagle transom grille, lamp standards; north/south facades 4 bays; rear (west) swing room/loading vestibule. Photo: front and side, cupola with weathervane, light brick.

## Match decision

- GERS `1dc04cc0-ba8c-4bae-bbd4-28837733d318` (Overture 2026-12-16.0, version 4,
  sources ['OpenStreetMap', 'Microsoft ML Buildings'], score 43.7, dist 13.4 m,
  area 326.7 m2, ML height 4.089345932006836).
- score 43.7, dist 13.4 m, area 326.7 m2, Overture name "Carthage Post Office", margin 18.7; huge merged neighbours (3103 m2, 1599 m2) rejected. Outline about 17.6x18.5 m NW of NRHP point.
- Anchor (-89.53480000, 32.73789272) = footprint ring vertex-mean;
  NRHP point [-89.53458908599998, 32.73773972200007] not used as origin.
- Flags: score>=34 with margin, name-confirmed.

## Model

- Frame: u south along east facade, v east (front +v to N. Pearl St.).
- Eave 5.8 m, total 10.6 m — 1 story over raised basement, hipped slate roof, square cupola; photo proportion.
- Palette: wall [0.68, 0.48, 0.34, 1], roof [0.32, 0.36, 0.4, 1], accent [0.85, 0.82, 0.72, 1],
  texture brick.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/4/3/3/4 = 3.40 HELD, footprintProblem none (see `JUDGE.md`). Largest-discrepancy fix: Roof split: hipped slate over lobby only, flat built-up roof with parapet/coping over work area; cupola over lobby; dark glass, toned slate; basement/areaway windows, limestone sill panels, triple-hung divisions.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
