---
nrhp_ref: '82001496'
name: Stuart Hotel
state: oklahoma
county: hughes
city: Stuart
address: Off US 270
gers_id: 8e7abed7-f6e3-4977-ad84-44666fb96478
overture_version: 2
status: finished
held_reason: null
lon: -96.09904825
lat: 34.90338752
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001496
sculpt: sculpt.py
anchor:
  lon: -96.09904825
  lat: 34.90338752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c76c7bd540658c0c40d53b6a373414055e4c6e3580658c0fa96dea3a3734140a3c629df580658c04fcfbbb1a073414099582ab9540658c0848659c3a07341404c76c7bd540658c0c40d53b6a3734140
  bbox:
  - -96.0991754
  - 34.9033415
  - -96.0989211
  - 34.9034336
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

# 82001496 — Stuart Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): true sloping shed porch on deck with fascia/sign panel, dormer faces moved to the side wall planes (were buried in the hip), wider six-bay side windows, corner boards/belt trim; addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1901-03 two-story rectangular frame hotel, hipped roof, two offset dormers both sides, shed front porch, three bays wide six long, weatherboard originally white (bare in photos), STUART HOTEL lettering north side not modelled, faces west. Photos front/side viewed.

## Match decision

Chosen GERS `8e7abed7-f6e3-4977-ad84-44666fb96478` v2, score 39.5, dist 0.5 m,
area 229.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.5m']. score39.5 dist0.5 margin39.5; margin 39.5 over next candidate score 0.0.
Anchor = footprint ring vertex-mean (-96.09904825, 34.90338752), never the NRHP point [-96.09892327499995, 34.903437946000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9×23.1 m block on footprint axes (u at 90.6°, front at +v, centre offset -0.0,-0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): true sloping shed porch on deck with fascia/sign panel, dormer faces moved to the side wall planes (were buried in the hip), wider six-bay side windows, corner boards/belt trim.

Heights eave 6.6 m / total 9.4 m from story count, nomination dimensions and
photo proportion. Palette wall [0.62, 0.55, 0.46, 1], roof [0.36, 0.34, 0.32, 1], accent [0.3, 0.28, 0.26, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 82001496 Stuart Hotel
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: shed front porch and three-bay west front do not read in render; hipped roof shows an odd valley/notch and side openings are sparse vs six-bay length.
footprintProblem: none
Critique: Two-story rectangular frame massing, hipped roof, offset dormers both sides and confident footprint (39.5, 0.5 m) fit; weatherboard palette coded, STUART HOTEL lettering absent.
Regression/detail check: Dormers/windows regular; chimney documented, no spurious spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: shed porch/six-bay sides/dormers now read; lettering absent, weatherboard plain.
footprintProblem: none
