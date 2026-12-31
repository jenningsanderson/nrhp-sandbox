---
nrhp_ref: '100000705'
name: Catalina Foothills Estates Job 265 House
state: arizona
county: pima
city: Tucson
address: 5276 N. Camino Real
gers_id: 66d743c4-78cb-4df2-9c60-e83f2bbe7555
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93058557
lat: 32.302331
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000705
sculpt: sculpt.py
anchor:
  lon: -110.93058557
  lat: 32.302331
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000cf053fbb8dbb5bc015037f53b32640407b7775d88ebb5bc033d472b1b32640404c38f4168fbb5bc0743392f3b4264040f8f1e1a38fbb5bc0629a8ea5b426404075e2170390bb5bc014252191b62640407497c45991bb5bc01a44b5d2b5264040c80be9f090bb5bc01b92a4b5b3264040756c4e6f90bb5bc01beec8fdb3264040c80e852a90bb5bc004e04499b2264040d45d7e4c90bb5bc034f44f70b126404075b405df8fbb5bc034c63d4cb1264040c2db831090bb5bc05f1d119daf264040ff6f36678ebb5bc0dce2d011af264040b764b03d8ebb5bc01d700278b026404006f4c29d8bbb5bc0a0de8c9aaf2640406bd3d85e8bbb5bc0468d53beb12640406b436a7f8cbb5bc0f81d1e1db22640409a99f4528cbb5bc0aa1e7a9cb32640407cf0daa58dbb5bc09266e20cb4264040cf053fbb8dbb5bc015037f53b3264040
  bbox:
  - -110.9307465
  - 32.3022177
  - -110.9303815
  - 32.3024465
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000705 — Catalina Foothills Estates Job 265 House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1930 Joesler Catalina Foothills Estates Job 265 House: stucco-clad mud-adobe, hierarchical core mass with radiating east/NW wings, low-pitched Mission-tile gabled/hipped roofs at varied heights, buttressed lower level/SE walls, south wrap-around covered porch under hipped tile roof on bracketed wood posts, arched south entry with stepped plastered stair wall, large fixed plate-glass windows, dark wood double-hung windows/French doors, grand fireplace chimney. Section 7 read; Photos PDF not digitized (2.0KB stub), text-only.

## Match decision

Chosen GERS `66d743c4-78cb-4df2-9c60-e83f2bbe7555` v2, score 38.0, dist 2.0 m,
area 404.8 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 38.0, dist 2.0m, area 404.8m2, bbox 34x25m; modelled core+wings shrunk centred in footprint.
Anchor = footprint ring vertex-mean (-110.93058557, 32.30233100), never the NRHP point
(-110.93062758899998, 32.30241075400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 30×20 m on footprint axes
   (u at 12°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.93, 0.88, 0.78, 1], roof [0.62, 0.34, 0.22, 1], accent [0.28, 0.2, 0.15, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 5.2 m /
total 7.4 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/3/3/4/3=3.20 HELD): arched south entry now in its own proud shed-gabled entry mass with plate glass flanking, porch split either side so it no longer hides the entry, and a steep stair descending south with a stepped plastered sidewall (tile-capped per step) legible in silhouette; corner buttresses rebuilt tapered/stepped in three shrinking layers; wing ends chamfered to suggest the radiating plan (full radiating angles still simplified -- caveat). Accent darkened to dark wood/glass. Regression vs stage 3: core-and-wings hierarchy, tile roofs, porch posts and grand chimney kept. Palette wall stucco, roof mission tile, accent dark wood/glass, trim porch/stair.

## Judge reviews

# Judge review — 100000705 Catalina Foothills Estates Job 265 House (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: core-and-wings massing is rectilinear and the arched south entry with stepped plastered stair wall does not read; buttresses are plain boxes at the corners.
footprintProblem: too-big

Critique: Text-only evidence. Hierarchical core with east/NW wings at varied heights, mission-tile hip/gable roofs, south wrap-around porch on posts, plate-glass/dark-wood openings and grand chimney are all attempted, and stucco/tile palette is apt. Radiating wing angles and buttressed lower level are simplified into orthogonal blocks. Footprint 34x25 m contains the house; model shrunk centred, identity strong (dist 2.0 m).

Regression/detail check: Window placement is regular per wing; detail check: chimney present as documented, porch posts/brackets simplified, no invented dormers.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: core-and-wings massing remains rectilinear/orthogonal rather than radiating, and openings are sparse shards against plain stucco walls
footprintProblem: too-big

Critique: Stage-5 fix verified (text-only evidence): arched south entry in proud shed-gabled entry mass with flanking plate glass, porch split either side, steep stair with stepped tile-capped plastered sidewall legible in silhouette, tapered/stepped corner buttresses, chamfered wing ends suggesting radiating plan. Stucco/mission-tile palette, varied wing heights and grand chimney kept. Footprint contains house with model shrunk centred, footprint capped at 3.

Regression/detail check: Regression vs stage 3: hierarchy, tile roofs, porch posts and chimney kept, entry no longer hidden by porch; detail check: stepped stair wall present, brackets simplified, no invented dormers.
