---
nrhp_ref: '85001869'
name: Wise, J. E., Building
state: arizona
county: santa_cruz
city: Nogales
address: 134 Grande
gers_id: 9a2e7b77-a2a0-4410-9e7f-f3f12d9b3791
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.94182302
lat: 31.33444762
eave_height_m: 7.0
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001869
sculpt: sculpt.py
anchor:
  lon: -110.94182302
  lat: 31.33444762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000221f4f2649bc5bc020feabd8a9553f400a08f7144abc5bc0ecd33b269c553f40e17a14ae47bc5bc0b88a6ab697553f404158d7b246bc5bc03e0edeb29e553f404e266e1544bc5bc0b70e69af99553f407eada64643bc5bc01960d50fa0553f40221f4f2649bc5bc020feabd8a9553f40
  bbox:
  - -110.9420216
  - 31.3343462
  - -110.9416062
  - 31.3346229
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001869 — Wise, J. E., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
1916 J.E. Wise Building, 2-story brick stucco commercial, flat parapet roof, steel casement facade / 8/1 rear, recessed entry/display + glass block, exaggerated quoins rear; originally two matching buildings, only Smith Building remains (form note); photo narrow Herald facade 2 upper windows, deep blank side. Modelled surviving narrow-front deep block within footprint, not full 120x50ft pair. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `9a2e7b77-a2a0-4410-9e7f-f3f12d9b3791` v1, score 90.0, dist 0.0 m, area 623.1 m², margin 53.2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-110.94182302, 31.33444762), never NRHP point [-110.94167230399995, 31.33441749900004]. Held/identity: awaiting judge; footprint 623m2 includes more than surviving building, modelled subset on modelled walls.

## Model / stages / palette / heights
1. Massing: modelled block 15×32 m on footprint axes (u 64.2°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Invented deep side-wall fenestration removed (blank side walls as photo); glass-block panel beside entry and exaggerated rear quoins added; front Herald facade/sign panel unchanged. Merged-footprint subset unchanged and still flagged.
Heights eave 7.0 m / total 7.5 m from form/photo proportion (inference where form silent). Palette wall [0.8, 0.72, 0.62, 1] roof [0.45, 0.44, 0.45, 1] accent [0.3, 0.27, 0.24, 1], texture stucco. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001869 (independent, az2-1 Santa Cruz)

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: modelled subset sits in a 623 m2 merged footprint and its deep side walls are fenestrated where the photo shows a largely blank side wall
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Narrow two-storey front with two arched upper windows, display window, door and blank sign panel matches the Herald facade. But the footprint includes more than the surviving building, side/rear window rows are invented against the blank-side evidence, and exaggerated rear quoins/glass block are absent. Lettering correctly not modelled.

Regression/detail check: Sign panel is blank (no fake lettering); no extra storey or roof feature invented.

## Re-judge (stage-5, independent)

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: modelled surviving block is an unverifiable subset of the 623 m2 merged footprint
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Blank deep side walls now match photo; narrow Herald front with two upper windows, display/entry, glass-block panel and exaggerated rear quoins present, sign panel blank. Merged footprint including more than the surviving building caps footprint fit.

Regression/detail check: Vs stage-3: invented side fenestration removed, documented glass block/quoins added; no lettering invented, openings regular.
