---
nrhp_ref: '02000735'
name: House at North Lehmberg Avenue
state: arizona
county: pinal
city: Casa Grande
address: 1105 N. Lehmberg Ave.
gers_id: 909a285a-68de-4654-88f3-b2c9b6ff6c6f
overture_version: 2
status: held
held_reason: 'identity_held: assumptive nearest, size/form converge'
lon: -111.74354617
lat: 32.8855203
eave_height_m: 3.4
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000735
sculpt: sculpt.py
anchor:
  lon: -111.74354617
  lat: 32.8855203
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ea3180a694ef5bc0d425885f56714040c6cecaac94ef5bc0d8bcaab35a71404006e6327f96ef5bc09c001eac5a71404012071a7d96ef5bc09701672959714040c49448a297ef5bc01a845e2459714040dcd6169e97ef5bc01becf25256714040ea3180a694ef5bc0d425885f56714040
  bbox:
  - -111.74363
  - 32.8854469
  - -111.7434479
  - 32.8855805
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: assumptive nearest, size/form converge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000735 — House at North Lehmberg Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Spanish Colonial/Mission Revival stucco house, east-facing, flat parapet roof with raised corners and tile coping, red-tile shed porch on wood post, arched porch/side entries, 3/1 wood casements, plain exterior chimney on north side breaking parapet, carport parapet extension. Photos viewed: stucco facade, tile porch left, arched entry, open carport right.

## Match decision

Chosen GERS `909a285a-68de-4654-88f3-b2c9b6ff6c6f` v2, score 38.1, dist 1.9 m,
area 214.0 m², sources OpenStreetMap, Microsoft ML Buildings.
score 38.1, dist 1.9m, area 214m2 vs <2000sqft house plus carport extension; margin 11.0 over 373m2 neighbour. L-polygon decomposed into main south block + NE carport wing, not bbox.
Next candidate: 0cef4c56-8fc8-45eb-a4d3-1051ac78834d score 27.1 dist 12.9 m area 373.0 m².
Identity: identity_held: assumptive nearest, size/form converge.
Anchor = footprint ring vertex-mean (-111.74354617, 32.8855203), never the NRHP point [-111.74358053299994, 32.885581029000036].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 0.6°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.9, 0.85, 0.76] texture stucco, ROOF [0.62, 0.28, 0.18], ACCENT [0.16, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.4 m / total 4.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000735 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: carport modelled as a flat dark slab on columns; nomination says its gabled roof is concealed by the extended front parapet, and the tile porch projects beyond the footprint
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Section 7/photo: one-storey Mission/Spanish Colonial stucco house, flat parapet with raised corners and tile coping, red-tile shed porch on a wood post, arched entries, 3/1 casements, plain north chimney breaking parapet, carport visually tied in by parapet extension. Model captures L main block + open carport wing, raised corner caps, tile coping band, tile porch, arch opening and north chimney. Openings are regular but generic (no 3/1 division read); identity is assumptive-nearest (score 38.1, 1.9 m, 214 m2 vs <2000 sq ft plus carport) yet size/form converge. Palette in sculpt.py is cream stucco/red tile, not the renderer's tan; renderer views the east front obliquely from behind the carport side.

## Regression / detail check
Stage-3 coping/caps/porch/chimney are evidence-based, no regression; windows stay regular rectangles. Silhouette detail correct: chimney and raised parapet corners, no invented dormer/signage.
