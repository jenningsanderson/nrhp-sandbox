---
nrhp_ref: '84000772'
name: Hill, Samuel, Hardware Company Warehouse
state: arizona
county: yavapai
city: Prescott
address: 232 N. McCormick St.
gers_id: b3da945d-67cf-450d-900b-051f5048cffc
overture_version: 2
status: finished
held_reason: null
lon: -112.47192736
lat: 34.5456437
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000772
sculpt: sculpt.py
anchor:
  lon: -112.47192736
  lat: 34.5456437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010919a76311e5cc0fcdde0b0d94541405ab741ed371e5cc0f0d302c5d94541406cf420f3371e5cc0ed287398d445414022ce797c311e5cc0f8325184d445414010919a76311e5cc0fcdde0b0d9454140
  bbox:
  - -112.4721649
  - 34.545548
  - -112.471769
  - 34.5457083
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000772 — Hill, Samuel, Hardware Company Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity confident 0.3m; footprint none; exterior evidence text/plan.

## Evidence (Section 7 read; Photos PDF viewed)

Samuel Hill Hardware warehouse, 1-story brick, partial basement, pitched metal roof, stepped parapets at gable ends, E-W longitudinal, plastered south/west walls, granite foundation, open eaves, 6 skylights (3/slope), west central freight opening 9x9.3ft + sash window + post-1924 brick chimney, south freight doors incl 18ft segmental-arch opening, east painted logo, north 3 segmental-arch basement doors. Text + plan photo viewed; exterior photo pages are plans/captions. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `b3da945d-67cf-450d-900b-051f5048cffc` v2, score 39.7, dist 0.3 m,
area 631.4 m², sources OpenStreetMap, Microsoft ML Buildings. score39.7 dist0.3m margin37.6, 631m2.
Identity: identity confident: score39.7 dist0.3m.
Anchor = footprint ring vertex-mean (-112.47192736, 34.5456437), never the NRHP point [-112.47197239099995, 34.545709446000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at -0.4°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.55, 0.3, 0.22, 1] / roof [0.55, 0.57, 0.58, 1] / accent [0.22, 0.3, 0.36, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 5.2 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): brick-red walls, plastered south/west overlays, granite foundation band, six skylights flush as sloped quads in roof pitches with centre bars, parapet caps.

## Judge reviews

# Independent judge — 84000772 Hill, Samuel, Hardware Company Warehouse

Scores: 3.5/3/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: pitched metal roof/skylights and plastered south/west walls are simplified; exterior evidence is text/plan rather than a clear elevation photo
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: E-W one-storey warehouse, stepped gable parapets, six skylight boxes (3/slope in code), west freight door/window, south freight/segmental-arch openings, north basement arch doors, chimney and east logo band match Section 7. Openings are appropriately sparse/regular. Brick texture applied throughout conflicts with plastered south/west walls; granite foundation band present. Footprint score 39.7 at 0.3 m.

Regression/detail check: Stage1->3 adds parapet steps/skylights/chimney/logo band; skylights are flat boxes and should sit flush in roof slopes. No signage lettering invented.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 4/3.5/4/4/4 = 3.90
Verdict: PASS
Largest discrepancy: exterior evidence is text/plan rather than a clear elevation photo, so skylight/opening placement cannot be fully verified visually
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: E-W one-storey warehouse with stepped parapets/caps, six skylights flush as sloped quads with centre bars, plastered south/west overlays over brick-red walls, granite foundation band, freight/segmental-arch openings, chimney and east logo band match Section 7/plan. Openings appropriately sparse/regular; materials from README palette (render tan/texture-blind). Confident 0.3 m footprint.

Regression/detail check: Improvement over stage-3 flat skylight boxes; skylights now sit in roof slopes, no signage lettering invented, no irregular openings. Silhouette (stepped parapets/chimney) evidence-based.
