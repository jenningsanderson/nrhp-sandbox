---
nrhp_ref: '92001635'
name: Cady Hall
state: arizona
county: santa_cruz
city: Patagonia
address: 346 Duquesne St.
gers_id: 15aeec1b-6275-4abd-9fe0-8d0df3fbd4c5
overture_version: 1
status: finished
held_reason: null
lon: -110.75397269
lat: 31.53893259
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001635
sculpt: sculpt.py
anchor:
  lon: -110.75397269
  lat: 31.53893259
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005503835a42b05bc0040dece7038a3f408af9032f44b05bc03c8e7ae3ff893f404f464bd441b05bc07847c66af3893f405bc0bae042b05bc055ede41df1893f40855ca96741b05bc07752ba4fe9893f40e19fadde3cb05bc08f5b8242f3893f4081ed60c43eb05bc043572250fd893f401bda006c40b05bc0eba7ffacf9893f405503835a42b05bc0040dece7038a3f40
  bbox:
  - -110.7541616
  - 31.5387163
  - -110.7537152
  - 31.5391221
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 92001635 — Cady Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
Cady Hall 1-story L-shaped plastered adobe, main hall truncated pyramidal roof, hotel wing gabled, connecting shed, sheet/tin + wood shingle, stone foundation, deep-set doors/windows, front porch restored simple unadorned; historic photo pyramidal hall + full porch + chimney. Footprint 856m2 L/extents 31x41; modelled hall + gabled wing, openings on modelled walls. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `15aeec1b-6275-4abd-9fe0-8d0df3fbd4c5` v1, score 54.7, dist 10.3 m, area 855.6 m², margin 19.6, sources ['OpenStreetMap'], evidence ['dist 10.3m', "name-sim 1.00 'Cady Hall'"]. Anchor = footprint ring vertex-mean (-110.75397269, 31.53893259), never NRHP point [-110.75413647299996, 31.53873645300007]. Held/identity: awaiting judge; exact name Cady Hall score54.7 dist10.3m, nearer small candidates rejected by name/size.

## Model / stages / palette / heights
1. Massing: modelled block 22×15 m on footprint axes (u 32.6°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Full hip replaced with truncated pyramidal roof (4 trapezoid slopes to flat rectangular cap with photo cap railing); porch roof lowered to 2.78-2.95m with own fascia, clear of 4.2m eave; stone foundation band added. L wing/chimney unchanged.
Heights eave 4.2 m / total 7.6 m from form/photo proportion (inference where form silent). Palette wall [0.88, 0.82, 0.72, 1] roof [0.5, 0.42, 0.36, 1] accent [0.32, 0.28, 0.24, 1], texture adobe. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 92001635 (independent, az2-1 Santa Cruz)

Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: main hall roof reads as a full hip rather than the documented truncated pyramidal roof, and porch roof merges into the eave line
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: L-shaped adobe composition with pyramidal-roof hall, full front porch on columns, gabled hotel wing and chimney matches the historic photo in massing. Openings are sparse/generic, deep-set reveals and stone foundation are not shown, and the 856 m2 L footprint is only partly modelled.

Regression/detail check: Chimney placement is modest; porch columns are simple as restored; no invented dormers or signage.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: openings remain sparse/generic and the 856 m2 L footprint is only partly modelled
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Truncated pyramidal hall roof with flat cap and cap railing replaces full hip; porch roof lowered clear of eave, stone foundation band added, gabled hotel wing/chimney retained. Massing matches historic photo.

Regression/detail check: Vs stage-3: roof/porch/foundation corrections, L composition unchanged; chimney rooted, no invented dormers/signage.
