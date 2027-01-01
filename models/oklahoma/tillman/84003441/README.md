---
nrhp_ref: '84003441'
name: Laney, J. D., House
state: oklahoma
county: tillman
city: Frederick
address: SW of Frederick
gers_id: 1b53bf3a-21e0-48de-b533-08b6fdc416c6
overture_version: 4
status: finished
held_reason: null
lon: -99.0736811
lat: 34.3390685
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003441
sculpt: sculpt.py
anchor:
  lon: -99.0736811
  lat: 34.3390685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef59d768b9c458c0673e8cb5642b414062f6b2edb4c458c091eb4bdb642b4140bb1006f9b4c458c02a5cea7b682b414048742a74b9c458c000af2a56682b4140ef59d768b9c458c0673e8cb5642b4140
  bbox:
  - -99.0738192
  - 34.3390109
  - -99.073543
  - 34.3391261
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003441 — Laney, J. D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3/3.5 = 3.20 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence

1928-29 one-story native-stone bungalow, intersecting gables cement-asbestos shingles, return cornices, stone gable ends with LANEY letters, large NE fireplace/chimney, 6/1 windows, front porch on four stone columns, limestone quoins, stone yard wall/arch (not modelled). Photos front/side viewed.

## Match decision

Chosen GERS `1b53bf3a-21e0-48de-b533-08b6fdc416c6` v4, score 90.0, dist 0.0 m,
area 307.8 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score 90; .
Anchor = footprint ring vertex-mean (-99.07368110, 34.33906850), never the NRHP point [-99.07373947899998, 34.33906919700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.2×12.2 m block on footprint axes (u at 1.1°, front at +v, centre offset 0.0,0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3/3.5 = 3.20 HELD — largest discrepancy: intersecting-gable stone bungalow reads as one long dark roof slab; front porch on four stone columns and LANEY gable letters/quoins do not read.
5. Fix round (stage 5): intersecting gables separated over projecting front cross-bay with stone gable/letter panel, porch deck + four thick stone columns under sloped roof, limestone quoins, return-cornice band, roof palette lightened to cement-asbestos grey. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 3.6 m / total 6.2 m from story count, nomination dimensions and
photo proportion. Palette wall [0.42, 0.36, 0.3, 1], roof [0.48, 0.46, 0.42, 1], accent [0.75, 0.7, 0.6, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 84003441 Laney, J. D., House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: intersecting-gable stone bungalow reads as one long dark roof slab; front porch on four stone columns and LANEY gable letters/quoins do not read.
footprintProblem: none
Critique: Point-in footprint, one-story native-stone massing, large chimney and regular 6/1 windows present; stone palette coded, return cornices/yard arch absent (arch not modelled as documented).
Regression/detail check: Windows regular; chimney documented, no spurious dormers/spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: intersecting gables/porch columns/quoins now read; LANEY lettering panel only, yard arch unmodelled.
footprintProblem: none
