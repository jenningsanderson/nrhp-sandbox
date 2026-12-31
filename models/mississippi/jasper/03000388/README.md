---
nrhp_ref: 03000388
name: Montrose Presbyterian Church
state: mississippi
county: jasper
city: Montrose
address: County Road 20
gers_id: a531c3bf-bb3f-47b4-afb8-2dcce11a8b27
overture_version: 2
status: finished
held_reason: null
lon: -89.2365962125
lat: 32.1233652625
eave_height_m: 5.5
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000388
sculpt: sculpt.py
anchor:
  lon: -89.2365962125
  lat: 32.1233652625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000941051f1244f56c0d90af54fcb0f4040e798e260254f56c0aa2a3410cb0f4040f38e5374244f56c0003b376dc60f404059b9bcde224f56c00b879455c70f40408e84c7c8234f56c0d3bd4eeacb0f40400ba30f4c244f56c08063cf9ecb0f404053978c63244f56c050696913cc0f40405266de05254f56c05c1723b7cb0f4040941051f1244f56c0d90af54fcb0f4040
  bbox:
  - -89.2366564
  - 32.123243
  - -89.2365033
  - 32.1234154
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000388 — Montrose Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- ca. 1910 Carpenter Gothic weatherboard church on brick piers, steep front-gable composition-shingle roof (Section 7).
- Bell tower about 48 ft with flared boxed eaves, centered recessed double-leaf entry under open-gabled cross-braced overhang, two round windows flanking tower about 16 ft up, tower vents near top.
- Five Gothic-arch 1/1 windows each side rising 11 ft; rear apse bay with side windows, Gothic window and door; photos confirm white church, dark steep spire.

## Match decision

- GERS `a531c3bf-bb3f-47b4-afb8-2dcce11a8b27` (Overture 2026-12-16.0, version 2,
  sources ['OpenStreetMap', 'Microsoft ML Buildings'], score 108.6, dist 0.0 m,
  area 164.4 m2, ML height 3.4376418590545654).
- score 108.6, NRHP point in footprint, area 164.4 m2, OSM+ML sources. OSM name reads "Montrose Baptist Church" - judged a mislabel: nomination says the church is surrounded by other modern churches and the 826.6 m2 footprint 28 m NW is presumably the Baptist church.
- Anchor (-89.23659621, 32.12336526) = footprint ring vertex-mean;
  NRHP point [-89.23662197799996, 32.12340291700008] not used as origin.
- Flags: score>=34 with margin, osm-name-mismatch-flagged.

## Model

- Frame: u SW across front, v NW (front +v, tower projection to v 12.7); nave v -5.3..9.5.
- Eave 5.5 m, total 14.6 m — bell tower about 48 ft (14.6 m) per Section 7; nave eave from photo.
- Palette: wall [0.92, 0.9, 0.84, 1], roof [0.24, 0.22, 0.2, 1], accent [0.35, 0.45, 0.55, 1],
  texture clapboard.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/3/3/4/3 = 3.20 HELD, footprintProblem unsure-match (see `JUDGE.md`). Largest-discrepancy fix: Tower lowered to 9.8 m with steep spire to the documented 48 ft total, flared eaves and decorative band; louvered vents (dark, slatted, 3 faces) replace Gothic glass; five equal 11 ft Gothic windows per side with nave walls segmented per bay so the rhythm reads regular; apse shrunk with its window on the apse face; entry posts/beam added. OSM name mismatch remains flagged, anchor unverified.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
