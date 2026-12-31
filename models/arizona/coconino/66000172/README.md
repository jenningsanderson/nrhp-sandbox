---
nrhp_ref: '66000172'
name: Lowell Observatory
state: arizona
county: coconino
city: Flagstaff
address: 1 mi. W of Flagstaff on Mars Hill
gers_id: 41c72028-823f-4b2f-ae37-ad40ca51049e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.66402485
lat: 35.20233743
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000172
sculpt: sculpt.py
anchor:
  lon: -111.66402485
  lat: 35.20233743
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000a1fa624a7fea5bc05ae322ade7994140fa2bbf677fea5bc024ca28e0e89941404e863eb37fea5bc04111e6d1e89941409b09e12c80ea5bc0fa1c69bae8994140715c210780ea5bc04e4f0e55e7994140ac74d25680ea5bc0c50fdfd3e69941408f5b278980ea5bc0f623eaaae5994140d621927c80ea5bc0c6e70423e599414024bfd94180ea5bc0d3399a7ee4994140182bc5e97fea5bc06e742909e4994140cba722707fea5bc0bb1171cee399414006da780b7fea5bc03ec27aede39941403c35f2d47eea5bc0747918ffe3994140011d41857eea5bc05089905fe49941407e3e25427eea5bc020bd3cf8e4994140f5882c2d7eea5bc019ccbadae5994140efb14f5b7eea5bc0a29520c8e6994140420ccfa67eea5bc07ed3aa4ce79941407e2480f67eea5bc054b02193e7994140a1fa624a7fea5bc05ae322ade7994140
  bbox:
  - -111.6640952
  - 35.2022646
  - -111.6639512
  - 35.2024193
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000172 — Lowell Observatory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Complex principal modelled: Clark 24-inch refractor housing, circular Ponderosa-pine structure 40ft diameter/25ft tall, moveable top like inverted bucket with flattish conical metal-covered lid opening from centre. Mausoleum/library/admin not modelled. Text+photos viewed (gate photo).

## Match decision

Chosen GERS `41c72028-823f-4b2f-ae37-ad40ca51049e` v3, score 34.9, dist 35.1 m,
area 149.2 m², name 'Clark Dome', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['polygon-overlap 1.00 of footprint']. complex: 5 contributing buildings; Clark Dome chosen by name/size, mausoleum candidate rejected.
Anchor = footprint ring vertex-mean (-111.66402485, 35.20233743), never the NRHP point [-111.6635683483103, 35.20236786572576].
Modelled rect 12.6×9.6 m on footprint PCA axes (u at -81.2°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 2, sides 2, floors [(0.9, 2.4)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.45, 0.32, 0.2, 1] / roof [0.55, 0.58, 0.6, 1] / accent [0.2, 0.18, 0.16, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 3.8 m / total 7.6 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

circular housing now dominant (r5.6m, 24-seg, centred; documented 40ft dia fitted to footprint depth), flattish bucket lid 5.4-7.6m with rim; black hanging slab replaced by flush stepped slit; rectangular annex shrunk to small entry vestibule. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 66000172 Lowell Observatory (Clark Dome) (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: rectangular annex block dominates the circular 40ft-diameter Clark housing and cone is too steep vs flattish inverted-bucket lid
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Complex of 5 contributing buildings; Clark Dome chosen by name/size is defensible, but model reads as a house-plus-cone rather than a 40ft dia./25ft tall circular pine structure with centre-opening lid. No observing slit legible. Pine/metal palette plausible.

## Regression / detail check
Large black slab/chimney hangs detached on cone (unevidenced silhouette element); sparse X windows; no dormers/signage; annex roof planes overlap dome awkwardly.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: 5-building complex represented by Clark Dome principal only; modelled 11.2m diameter vs documented 40ft (12.2m) and slit reads as black debris on lid
footprintProblem: complex

### Critique
Stage-5 is a major improvement: circular housing now dominant with flattish inverted-bucket lid and rim, annex shrunk to entry vestibule, hanging black slab replaced. Both views read as round pine housing (palette pine/metal lid; renderer tan ignored) at near documented 25ft height. Stepped slit still renders as disconnected black blobs, few openings, mausoleum/library/admin excluded capping footprint.

### Regression / detail check
Annex-dominance and hanging-slab regressions fixed vs stage-3; no floating elements except slit blobs visually detached. No invented dormers/signage/chimney; silhouette now correct circular form.
