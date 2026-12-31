---
nrhp_ref: '88001378'
name: Hugo Armory
state: oklahoma
county: choctaw
city: Hugo
address: Jefferson and Third Sts.
gers_id: 35686ed8-78bf-4b2b-b5f0-b4f83c86ab46
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.51045113
lat: 34.00842179
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001378
sculpt: sculpt.py
anchor:
  lon: -95.51045113
  lat: 34.00842179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000609912a4ade057c013df3fcc14014140244d17bdaee057c03759fed714014140b21e08daaee057c0a6b73f170d014140cec06d12a8e057c0d0dac8d00c014140748f11f5a7e057c0900024891401414050e4a48ba8e057c0a23d038f1401414051cd9b79a8e057c0528e13701901414095229e91ade057c05ef415a419014140609912a4ade057c013df3fcc14014140
  bbox:
  - -95.5106721
  - 34.0082036
  - -95.5102513
  - 34.008595
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001378 — Hugo Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3/2.5/2.5/3/2.5 = 2.70 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1936 WPA Hugo Armory, single story rectangular 140x96 ft, untooled uncoursed multicolour native sandstone, 18-in walls; high-ceiling portion arched roof, other section flat roof, both parapets; pilasters at corners/doorways, hint of Art Deco. Photo viewed: massive stone arched end wall, long side elevation.

## Match decision

Chosen GERS `35686ed8-78bf-4b2b-b5f0-b4f83c86ab46` v4, score 34.1, dist 5.9 m,
area 1468.2 m², sources Microsoft ML Buildings. Score 34.1 dist 5.9 m area 1468 m2, margin over 300 m2 neighbour; bbox 38x43 m vs documented 42.7x29.3 m rotated/merged parapet footprint, identity confident, footprint oversize flagged.
Anchor = footprint ring vertex-mean (-95.51045113, 34.00842179), never the NRHP point
(-95.51019947499998, 34.00847066600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -1.4°,
   u -19.8..18.4 m, v -23.7..18.8 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3/2.5/2.5/3/2.5 = 2.70 HELD — largest discrepancy: footprint bbox 38x43 m vs documented 140x96 ft (42.7x29.3 m) oversize/merged; arched-roof high portion and massive stone end wall flattened.
5. Fix round (stage 5): modelled at documented 140x96 ft inside oversize/merged footprint; faceted barrel drill-hall roof with arched stone end walls, flat parapeted section, long-side pilasters/windows, stepped Deco entry parapet. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 5.2 m / total 8.6 m from nomination
description and photo proportion. Palette wall [0.52, 0.42, 0.34, 1] roof [0.38, 0.36, 0.34, 1]
accent [0.25, 0.24, 0.23, 1], texture stone. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001378 Hugo Armory
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: footprint bbox 38x43 m vs documented 140x96 ft (42.7x29.3 m) oversize/merged; arched-roof high portion and massive stone end wall flattened.
footprintProblem: too-big
Critique: Single-story native sandstone armory massing, parapets, corner/doorway pilasters coded; openings sparse, Art Deco hint absent in render.
Regression/detail check: Openings regular where present; arched silhouette understated, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: oversize/merged footprint unchanged; documented 140x96 ft barrel/flat sections now read, stone texture/Deco detail still thin.
footprintProblem: too-big
