---
nrhp_ref: '87001437'
name: Tumacacori Museum
state: arizona
county: santa_cruz
city: Tumacacori
address: Tumacacori National Monument
gers_id: 6105dde5-404c-416b-930e-dd553c7e0bfe
overture_version: 3
status: finished
held_reason: null
lon: -111.05100846
lat: 31.56783374
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001437
sculpt: sculpt.py
anchor:
  lon: -111.05100846
  lat: 31.56783374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007f2370da42c35bc04ba71a6261913f40130b218c44c35bc03f9d3c7661913f40e9a27c9c44c35bc0ebc6bb2363913f404ef5bfb744c35bc0f06316eb65913f40fa07365346c35bc0313f373465913f40d0e748d345c35bc01a9e037058913f409b19a2af45c35bc0ed116a8654913f40c56dd9c644c35bc0db5ec1ec54913f4089df5ee344c35bc020eba9d557913f40b378b13044c35bc0c743842458913f408a100d4144c35bc0a2f19fc959913f408cf1063d40c35bc0ea89f89859913f407ab4273740c35bc0accf30105f913f40492a53cc41c35bc0a0c552245f913f40f62bf8c841c35bc05dca541c62913f40ea6399d942c35bc08044132862913f407f2370da42c35bc04ba71a6261913f40
  bbox:
  - -111.0511673
  - 31.567696
  - -111.0507944
  - 31.5679614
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

# 87001437 — Tumacacori Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
Tumacacori Museum 1937 Mission Revival adobe on concrete, ~5500sqft, flat parapet built-up roof stepped coping, western corner finials, west main entrance carved wood doors under enormous shell motif, portals with adobe piers, view room; photo1 adobe walls/garden only, text primary. Modelled main block + portal wings; shell represented as trim panel (not sculpted shell). Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `6105dde5-404c-416b-930e-dd553c7e0bfe` v3, score 113.5, dist 0.0 m, area 531.9 m², margin 93.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.94 'Tumacácori Museum'"]. Anchor = footprint ring vertex-mean (-111.05100846, 31.56783374), never NRHP point [-111.05104744499994, 31.567834402000074]. Held/identity: awaiting judge; name match score113.5 point-in-footprint.

## Model / stages / palette / heights
1. Massing: modelled block 30×17 m on footprint axes (u -0.8°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Flat trim panel replaced with enormous scallop-shell fan over west entrance (layered arches, radial ribs, scalloped rim, carved-door stiles); portal wings pulled back from +5m to +3.2m toward footprint. Adobe massing/finials unchanged.
Heights eave 4.6 m / total 5.4 m from form/photo proportion (inference where form silent). Palette wall [0.86, 0.76, 0.62, 1] roof [0.55, 0.5, 0.44, 1] accent [0.34, 0.28, 0.22, 1], texture adobe. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 87001437 (independent, az2-1 Santa Cruz)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: enormous shell motif over the west entrance is only a flat trim panel, and portal-wing arrangement is weakly evidenced by the garden/parking photo
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Adobe flat-parapet main block with finials, arched central entry, portal wings with arched openings and adobe palette follow the nomination text; name/point-in-footprint match is strong. Modelled wings extend the plan beyond a simple reading of the 532 m2 footprint, view room and carved doors are not distinct, and photo evidence for the front is poor.

Regression/detail check: Finials are small corner elements, not towers; no tile roof invented for this flat-roof museum.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: scallop-shell fan is stylised, view room/carved doors are indistinct and front photo evidence is poor
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Enormous shell motif now modelled as layered fan with radial ribs/scalloped rim over west entrance; adobe flat-parapet main block, finials and portal wings pulled back toward footprint. Name/point-in-footprint match strong, area fits ~5,500 sq ft.

Regression/detail check: Vs stage-3: shell and wing pull-back only; finials remain finials not spires/statues, portal arches regular.
