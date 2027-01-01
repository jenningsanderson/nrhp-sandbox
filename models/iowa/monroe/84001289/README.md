---
nrhp_ref: '84001289'
name: Noble-Kendall House
state: iowa
county: Monroe
city: Albia
address: 209 E. Benton Ave.
gers_id: 6c3ebbe8-2d1e-4297-9472-5ccd96e80573
status: held
verdict: held
held_reason: "independent re-judge stage-5 below bar (mean 3.2); wrong-shape merged rectangle footprint; mean below bar despite portico fix"
lon: -92.8050918
lat: 41.027388
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001289
quality:
  verdict: held
  score: 3.2
  mean: 3.2
  scores: {massing_roof: 3.4, openings_bays: 3.2, features: 3.5, materials_color: 3.4, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: "independent re-judge stage-5 below bar (mean 3.2); wrong-shape merged rectangle footprint; mean below bar despite portico fix"
  review_status: "independent re-judge stage-5 (not sculptor), 2026-12-31"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.8050918
  lat: 41.027388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000002d414640853357c0e694809884834440eae923f0873357c0878c47a984834440a323b9fc873357c0a2b8e34d7e834440ce380d51853357c001c11c3d7e8344402d414640853357c0e694809884834440
publishable: false
---

# 84001289 - Noble-Kendall House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, candidate; stage 4 was the judge gate, no model). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos. No generic generator, no photo textures, no Mapillary used. Index/county README not touched. Status **held**, verdict **held**, held pending independent re-judge after the stage-5 fix; scores above are the stage-3 independent judge's, unchanged until re-judged.

## Evidence

1907, 2.5-story vernacular/Neoclassical, main block 50x25 ft 7 in, grey concrete block (rusticated ashlar walls, smooth water table/sills/lintels, belt course between floors, beaded joints), slate compound hipped roof imbricated with terra-cotta ridge tile, two hipped dormers shingle siding, one central chimney, two-story facade portico free-standing rusticated-block columns with concrete capitals, stucco pediment, Palladian window, cornice returns, reinforced-concrete deck, rusticated balustrade. Facade south on north side of Benton Ave. Photos looking NW/SW: portico, deep east elevation.

## Match decision / footprintProblem

footprintProblem: **wrong-shape**. Matched GERS `6c3ebbe8-2d1e-4297-9472-5ccd96e80573` v4 retained (see Gaps). FOOTPRINTS in sculpt.py carries gersId/version/outline; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows at nomination bay counts.
3. Materials/refinement: bands/cornice/water table, texture and wall colour.
4. Judge gate: independent judge below bar (see JUDGE.md); no geometry change.
5. Stage-5 fix (judge largest discrepancy: portico column mass/material): round posts replaced by square rusticated-block piers with plinths, concrete capitals and rusticated joint strips, both portico floors; solid rusticated balustrade panels with centre entry open; rear apartment block stepped (lower, narrower upper step) with its own belt/cornice bands and side windows moved onto its actual walls (previously floating off the rear elevation); dormers rebuilt hipped with shingle-siding strips; cornice returns and enlarged ridge tile. Wrong-shape footprint unchanged. Candidate = stage 5.

## Palette / heights

Eave 7.6 m, total 11.0 m (nomination dimensions where given, else photo proportion).

## Gaps

- ML footprint 14.0x21.7 m is a plain rectangle merging portico+main block+rear apartment; width matches 50 ft main block but shape/depth simplified - wrong-shape. Rear apartment form, dormer slopes and side bay rhythm inferred from photos; screened 2nd-floor portico windows non-extant per text, omitted.
- Independent re-judge of the stage-5 candidate still owed; scores above are the stage-3 independent judge's and do not yet reflect the fix round.

## Re-Judge — stage 5 (independent, 2026-12-31)

Independent re-judge agent (not the sculptor; session 9b845ff4-22ff-4c80-bb98-956ed90c320a), Iowa W3-10. Evidence: `render.png` stage-5 render (candidate.gltf verified byte-identical to `rounds/stage-5.gltf` by sha256) vs NPS nomination text/photos from cache only (no new NPS fetch, no Overpass), README/JUDGE.md stage-3 scores and stage-5 fix description. No sculpt edits made by judge.

Scores (massing_roof / openings_bays / features / materials_color / footprint_fit): 3.4 / 3.2 / 3.5 / 3.4 / 2.5 — mean 3.2. Pass bar mean ≥3.5, none <3, footprint_fit ≥3: **FAIL — held, ships with quality noted, publishable false**. footprint_problem: wrong-shape.

Stage-5 fix verified: square rusticated portico piers with plinths/capitals/joint strips on both floors, solid balustrade with centre opening, stepped rear apartment block with bands and windows on its walls, hipped shingled dormers, cornice returns/ridge tile. Regression/detail: bays regular, Palladian/portico hierarchy reads, no invented ornament; ridge tile reads heavy. Grey rusticated block and slate compound hip match photos/text. Footprint remains plain 14.0x21.7 m rectangle merging portico+main+rear, so fit stays 2.5. Largest discrepancy: footprint wrong-shape, then rear-block/dormer simplification. Next: footprint rematch; lighten ridge tile.
