---
nrhp_ref: '74000466'
name: Lakeport Plantation
state: arkansas
county: chicot
city: Shives
address: About 3 mi. SE of Shives, off AR 142
gers_id: 8d0356cd-5f52-48c1-84d3-bcc6c816658b
overture_version: 4
status: finished
held_reason: null
lon: -91.1554702
lat: 33.25688777
eave_height_m: 10.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000466
sculpt: sculpt.py
anchor:
  lon: -91.1554702
  lat: 33.25688777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001600000008e00b38f0c956c0096d3997e2a04040af66f8aaf0c956c062985d41e4a04040fcd29112f1c956c0d98640e4e3a0404025975a4af1c956c0decdaed6e4a040404337a04af2c956c0cdaa741ce4a04040313fdc7af2c956c0f00a8edce4a04040530ceb21f5c956c0fdec9117e3a04040e8f9d346f5c956c050752387e3a0404017331d95f6c956c0629e95b4e2a04040ed6e545df6c956c08c65fa25e2a04040e7dc92c1f6c956c01591bccee1a04040ed6e545df6c956c0dbac5516e0a04040edcd14dff5c956c0ab84dd66e0a04040c4094ca7f5c956c00574ba87dfa0404054292ca7f3c956c0046e8214e1a04040138255f5f2c956c0e88e5951dea0404013e11577f2c956c0caa3c0a7dea04040d1f18755f2c956c065de4f32dea04040a992b712f0c956c0ab9e82b2dfa040409dcdf45cf0c956c08d9944bde0a040400e72cdd3efc956c0bca71721e1a0404008e00b38f0c956c0096d3997e2a04040
  bbox:
  - -91.1556858
  - 33.2567809
  - -91.1552629
  - 33.2569843
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000466 — Lakeport Plantation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
c.1850 two-story cypress-frame Classical plantation house, five-bay main block approx 60ft across x 40ft deep excluding rear ell (original double kitchens), two-story portico with triangular pediment gable and centered rose window dominating three of five bays, low-pitched hip roof, weathered clapboard, wide plain entablature with boxed cornice, floor-to-ceiling ~12ft 15-light windows on entry facade, other windows 12-light, ceiling heights ~16ft/14ft, two brick outbuildings (not modelled), former two-story side porch no longer intact.

## Match decision

Chosen score 115.0 point-in-footprint, exact name 'Lakeport Plantation', area 527.9m2 complex outline including portico/rear ell; modelled documented 18.3x12.2m main block + portico + rear ell within it.
Chosen GERS `8d0356cd-5f52-48c1-84d3-bcc6c816658b` v4, candidate score 115.0,
dist 0.0 m from its source record point, area 527.9 m²,
sources OpenStreetMap. Anchor = footprint ring vertex-mean
(-91.1554702, 33.25688777), never the NRHP point [-91.15547727899997, 33.25691939700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 18.3×12.2 m
   on footprint axes (u at 201.5°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 10.4 m / total 12.4 m from nomination form and
story count. Wall [0.82, 0.79, 0.72, 1], roof [0.36, 0.34, 0.32, 1], accent [0.3, 0.32, 0.3, 1],
texture clapboard. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 74000466 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/74000466-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: two interior chimneys are inferred rather than documented, and the rear kitchen ell/portico placement within the complex outline is approximate
footprintProblem: complex

## Critique

Five-bay two-story main block at documented 60x40 ft, low hip roof, two-story portico dominating the center bays with pediment, rose-window disc, entablature/boxed cornice band, mid-level portico deck and tall floor-to-ceiling front windows all match Section 7. Four portico columns and regular side/rear windows read well. Weathered clapboard palette is plausible. Complex footprint includes portico/rear ell; outbuildings correctly not modelled.

## Regression / detail check

Window regularity: regular tall sash rhythm both floors. Silhouette: pediment/rose window correct, no statue/spire confusion; inferred chimneys are the main unevidenced silhouette addition.
