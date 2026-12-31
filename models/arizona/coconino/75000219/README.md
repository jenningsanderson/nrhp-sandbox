---
nrhp_ref: '75000219'
name: Ranger's Dormitory
state: arizona
county: coconino
city: Grand Canyon
address: Off AZ 64 in Grand Canyon National Park
gers_id: 2b7a1141-6527-47e2-b41c-7be041cf14cb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.13687934
lat: 36.05534417
eave_height_m: 3.1
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000219
sculpt: sculpt.py
anchor:
  lon: -112.13687934
  lat: 36.05534417
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d7f26f3cc4085cc068bbf8911107424027a5fb94be085cc0781a7ad51407424027a25f5bbf085cc0239ae55718074240a9a5b915c2085cc012633ec516074240fcff3861c2085cc047b87f1b1807424090d0e000c4085cc000b0952b1707424001d1ddbfc3085cc084c2fb05160742409b4a500dc5085cc0cba20b4515074240d7f26f3cc4085cc068bbf89111074240
  bbox:
  - -112.1370271
  - 36.0552237
  - -112.1366322
  - 36.0554304
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 75000219 — Ranger's Dormitory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Ranger's Dormitory: approx 55x25ft large stones in cement, wood gable ends, wood shingle roof with log rafters, off-centre front door at grade, east door with steps, stone fireplace/chimney west end, small rear cement-block addition. Text+photo viewed.

## Match decision

Chosen GERS `2b7a1141-6527-47e2-b41c-7be041cf14cb` v2, score 26.1, dist 13.9 m,
area 465.1 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 13.9m']. identity_held assumptive nearest 13.9m; footprint 465m2 merged/oversize vs 55x25ft building, modelled at documented size within it.
Anchor = footprint ring vertex-mean (-112.13687934, 36.05534417), never the NRHP point [-112.13708329599996, 36.05547359000008].
Modelled rect 15.0×8.4 m on footprint PCA axes (u at 22.5°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 6, sides 2, floors [(0.9, 2.5)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.6, 0.54, 0.46, 1] / roof [0.42, 0.36, 0.3, 1] / accent [0.35, 0.28, 0.2, 1], texture stone — from documented materials, not generic tan.
Heights eave 3.1 m / total 5.0 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

resized to documented 55x25ft centred in merged footprint; off-centre front door + east door with steps legible; rear addition small/attached at rear (was large front block); X panes -> narrow dark. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 75000219 Ranger's Dormitory (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 465m2 merged/oversize footprint vs documented 55x25ft (approx 128m2) building; identity_held assumptive nearest
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Long stone gable block, wood-shingle roof palette, west stone chimney and rear addition suggestion match text/photo, but addition renders as a large front block and off-centre/east doors with steps are not legible. Modelled at documented size within footprint, which is honest but footprint fit remains low.

## Regression / detail check
Windows regular but X-paned and sparse vs photo; chimney evidenced; no dormers/signage invented; addition block detached-looking.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: 465m2 merged/oversize footprint vs documented 55x25ft building; identity_held assumptive nearest
footprintProblem: merged

### Critique
Stage-5 resized to documented 55x25ft centred in footprint, off-centre front and east doors with steps, small attached rear addition, dark narrow panes. Long low stone mass, wood gable ends/shingle roof palette and west stone chimney read well both views. Footprint/identity cap holds score below pass despite good principal model.

### Regression / detail check
Large front block and X-pane regressions fixed vs stage-3; rear addition attached. Opening rhythm sparse but evidenced; chimney evidenced; no invented dormers/signage.
