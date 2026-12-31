---
nrhp_ref: '95001417'
name: Patterson Hospital
state: oklahoma
county: stephens
city: Duncan
address: 929 W. Willow Ave.
gers_id: d4472b84-ec3d-49a1-ad30-e074b0f444fd
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.95944751
lat: 34.50122082
eave_height_m: 10.7
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001417
sculpt: sculpt.py
anchor:
  lon: -97.95944751
  lat: 34.50122082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000490ed8d5647d58c0c5a9d6c22c404140d2c3d0ea647d58c00eec42bd2a404140529e79396c7d58c07f45c88a2b4041405ded725b6c7d58c021edda39284041403baa9a206a7d58c086ccf0fa27404140e7c2482f6a7d58c0b784d7892640414024264d28697d58c05d537b6c2640414000ac8e1c697d58c0987f999427404140a8b118d0667d58c0d4df015427404140bf380202677d58c04809b07e224041401549055f627d58c02a0aaafc2140414015bfcef2617d58c0601278712c404140490ed8d5647d58c0c5a9d6c22c404140
  bbox:
  - -97.9597386
  - 34.5010372
  - -97.9591033
  - 34.501366
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001417 — Patterson Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 2.5/1.5/2/3/2 = 2.20 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1928 Patterson Hospital, three-story Plains Commercial white modular brick, 35 ft high, 38x100 ft excl. centrally projecting front/rear entrance wings, flat asphalt roof, cast-concrete parapet corbelling, 1/1 windows concrete lug sills (front 4/floor each side of wing), south entry stairs + small portico square brick columns + nameplate, rear ground entry metal awning. Photo viewed: 3-story brick block, regular windows, fire escape rear.

## Match decision

Chosen GERS `d4472b84-ec3d-49a1-ad30-e074b0f444fd` v4, score 39.4, dist 0.6 m,
area 1243.2 m², sources Microsoft ML Buildings. Score 39.4 dist 0.6 m area 1243 m2 bbox 57x35 m far exceeds documented 30.5x11.6 m + wings: merged/oversize footprint; documented block modelled inside footprint, footprintProblem merged flagged, identity by point/size of main block.
Anchor = footprint ring vertex-mean (-97.95944751, 34.50122082), never the NRHP point
(-97.95942013799998, 34.50131698900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -3.8°,
   u -26.7..30.5 m, v -18.3..17.0 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 2.5/1.5/2/3/2 = 2.20 HELD — largest discrepancy: windows float in detached grids around a small central block (frame mismatch vs merged 57x35 m footprint); documented 38x100 ft three-story block/portico not assembled.
5. Fix round (stage 5): window grids on documented 38x100 ft block + entrance wings (no detached grids), south portico/nameplate, corbelled parapet with brackets, lug-sill bands, rear awning/fire-escape platforms; merged footprint flag unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 10.7 m / total 11.3 m from nomination
description and photo proportion. Palette wall [0.8, 0.74, 0.66, 1] roof [0.38, 0.36, 0.35, 1]
accent [0.45, 0.4, 0.34, 1], texture brick. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 95001417 Patterson Hospital
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/1.5/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: windows float in detached grids around a small central block (frame mismatch vs merged 57x35 m footprint); documented 38x100 ft three-story block/portico not assembled.
footprintProblem: merged
Critique: White modular brick palette, flat parapet and regular 1/1 rhythm coded in the floating grids; entrance wings, corbelling, portico and nameplate do not read as a building.
Regression/detail check: Window grids internally regular but detached—major regression; no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged/oversize footprint unchanged; documented 38x100 ft block/portico now assembled, no detached window grids.
footprintProblem: merged
