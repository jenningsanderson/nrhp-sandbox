---
nrhp_ref: '88001386'
name: Holdenville Armory
state: oklahoma
county: hughes
city: Holdenville
address: US 270 and N. Butts St.
gers_id: 0264c1b8-6883-46c6-970c-91522ada22d8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.38397473
lat: 35.08645215
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001386
sculpt: sculpt.py
anchor:
  lon: -96.38397473
  lat: 35.08645215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ab0f7fa88f1858c0bfbdc6890a8b414051f52b9d8f1858c0dc35d71f178b41403c6fbe6c961858c07d2d9e30178b414060e97c78961858c060b58d9a0a8b4140ab0f7fa88f1858c0bfbdc6890a8b4140
  bbox:
  - -96.384184
  - 35.0862591
  - -96.3837655
  - 35.0866452
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001386 — Holdenville Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): flat slab lowered, true segmented barrel roof with stepped arch ends, eight dark garage-door panels/lintels, stepped pilaster caps, Art Deco corner panels, dark casements; addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence

1936 WPA single-story red-brick armory, high central arched-roof portion flat-roof side extensions, metal casements singly, stepped pilasters decorative brick corners/doorways limestone parapet caps Art Deco allusion, eight garage doors west. Photos front/entrance/side viewed.

## Match decision

Chosen GERS `0264c1b8-6883-46c6-970c-91522ada22d8` v4, score 90.0, dist 0.0 m,
area 1608.0 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in score90 area1608; margin 77.9 over next candidate score 12.1.
Anchor = footprint ring vertex-mean (-96.38397473, 35.08645215), never the NRHP point [-96.38392218899997, 35.086587708000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.9×42.5 m block on footprint axes (u at 179.6°, front at +v, centre offset -0.0,0.0), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.
5. Judge fix (stage 5): flat slab lowered, true segmented barrel roof with stepped arch ends, eight dark garage-door panels/lintels, stepped pilaster caps, Art Deco corner panels, dark casements.

Heights eave 6.8 m / total 9.2 m from story count, nomination dimensions and
photo proportion. Palette wall [0.5, 0.27, 0.22, 1], roof [0.36, 0.34, 0.33, 1], accent [0.78, 0.72, 0.62, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 88001386 Holdenville Armory
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: high central arched-roof portion is flattened into the flat roof plane; eight west garage doors, stepped pilasters and Art Deco brick corners do not read.
footprintProblem: none
Critique: Point-in footprint (90, 1608 m2), single-story red-brick armory massing with side extensions and limestone caps coded; metal casements sparse in render.
Regression/detail check: Openings regular where present; arched silhouette understated, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: barrel roof/garage doors/Deco corners now read; openings/materials still plain, mean below pass bar.
footprintProblem: none
