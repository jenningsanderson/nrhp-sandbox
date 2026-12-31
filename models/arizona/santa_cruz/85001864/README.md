---
nrhp_ref: '85001864'
name: Miller, Hugo, House
state: arizona
county: santa_cruz
city: Nogales
address: 750 Petrero
gers_id: e04e630f-ea25-4163-8f6e-e38545a0bf99
overture_version: 1
status: held
held_reason: margin 3.6 over rival; size convergence only
lon: -110.935571
lat: 31.34256782
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001864
sculpt: sculpt.py
anchor:
  lon: -110.935571
  lat: 31.34256782
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000021c9acdee1bb5bc0167948e7b2573f40dbc35e28e0bb5bc048293284ad573f40e141b3ebdebb5bc034daaa24b2573f40284701a2e0bb5bc02ba96e89b7573f4021c9acdee1bb5bc0167948e7b2573f40
  bbox:
  - -110.935661
  - 31.3424914
  - -110.935481
  - 31.3426443
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: margin 3.6 over rival; size convergence only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001864 — Miller, Hugo, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
Craftsman bungalow 45x30ft, concrete brick, cobblestone foundation/piers, gable asphalt-shingle roof, gable ventilator dormer, exposed rafters, 1/1 double-hung + bay window north, central entry porch cobblestone piers; photo: front dormer, stone porch piers/wall (wall not modelled). Stories OCR unclear, photo 1 story. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `e04e630f-ea25-4163-8f6e-e38545a0bf99` v1, score 36.8, dist 3.2 m, area 142.9 m², margin 3.6, sources ['Google Open Buildings'], evidence ['dist 3.2m']. Anchor = footprint ring vertex-mean (-110.93557100, 31.34256782), never NRHP point [-110.93546484399997, 31.342534929000067]. Held/identity: awaiting judge; identity_held assumptive: score36.8 dist3.2m margin only 3.6 over 242.9m2 neighbour, size fits documented 45x30ft.

## Model / stages / palette / heights
1. Massing: modelled block 13.2×9.5 m on footprint axes (u -42.5°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Cobblestone foundation band, stacked-stone porch piers and cheek walls, exposed rafter brackets, and documented side bay window with shed roof and 3 windows added; conflicting side window removed. Massing/dormer unchanged.
Heights eave 3.4 m / total 5.6 m from form/photo proportion (inference where form silent). Palette wall [0.62, 0.55, 0.48, 1] roof [0.5, 0.48, 0.46, 1] accent [0.3, 0.26, 0.22, 1], texture stone. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001864 (independent, az2-1 Santa Cruz)

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: cobblestone porch piers/foundation and documented north bay window are absent; porch supports are plain wall-coloured blocks
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: One-storey Craftsman massing, gable roof, front dormer, central door, flanking windows and porch roof match the photo; footprint area is close to documented 45x30 ft though identity margin over the neighbour is small (3.6). Stone texture/colour does not read as cobblestone, exposed rafters are not visible, and the bay window is missing.

Regression/detail check: Dormer is a dormer, not a second storey; chimney is modest; openings are regular without invented complexity.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: cobblestone texture still reads as generic stone/tan wall and identity margin over neighbour is only 3.6
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Craftsman gable massing, front dormer, central entry, cobblestone foundation/piers/cheek walls, exposed rafters and documented side bay window with shed roof now present. Footprint area fits 45x30 ft.

Regression/detail check: Vs stage-3: documented stone/bay/rafter features added, conflicting side window removed; dormer is a dormer not spire, windows regular.
