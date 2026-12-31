---
nrhp_ref: '86001139'
name: Elliott, S. T., House
state: arizona
county: mohave
city: Kingman
address: 537 Spring St.
gers_id: 8c8efb83-94f5-4dc5-953a-b5abba7f1c8e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04939496
lat: 35.19150637
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001139
sculpt: sculpt.py
anchor:
  lon: -114.04939496
  lat: 35.19150637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000fdce407628835cc09fbaa8cc839841403f4ba13d28835cc0c30655b4839841405748540328835cc04555021885984140f7819a1029835cc0aa1a738d85984140eb77bc2429835cc03318231285984140cce20f502b835cc0cd1e6805869841407ecffef62b835cc0405c830882984140d36064132a835cc0bec51e358198414014f4cdec29835cc0f390291f82984140a3c85a4329835cc0463360da81984140c10f183529835cc0d5496c2d829841405c78b9e328835cc0a697bd1182984140cd78b6a228835cc052f5865682984140e5a37b8c28835cc04070f0e082984140a4e2ff8e28835cc081bba24a83984140fdce407628835cc09fbaa8cc83984140
  bbox:
  - -114.0495584
  - 35.1914431
  - -114.0493172
  - 35.19159
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001139 — Elliott, S. T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1917 Craftsman bungalow 35x55ft, wood/stucco, first story stone raised basement, gable asphalt shingles slotted exposed eaves cut/curved ends, 6/1 discrete + 4/1-6/1-4/1 triplet + 8-lite windows, central entry original wood framing, stone-column porch 3/4 around house cut-wood rails, octagonal turret SE corner 8/1 windows with roof, vent slots under gables, uncoursed rock front wall. Form+photo read/viewed.

## Match decision

Chosen GERS `8c8efb83-94f5-4dc5-953a-b5abba7f1c8e` v2, score 25.6, dist 14.4 m,
area 230.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest 230.9m2 dist14.4m score25.6 assumptive <=25m identity_held; area incl. wraparound porch vs 35x55ft. Bonelli/Kayser name candidates rejected (other houses).
Anchor = footprint ring vertex-mean (-114.04939496, 35.19150637), never the NRHP point
(-114.04925292599995, 35.19137867400008). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.7×18.5 m block on footprint axes (u at 74.9°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): stone-column porch wrapped around front and both sides (3/4 wrap) with decks, shed roofs, stone columns and cut-wood rails, triplet rhythm, gable vent slots, rock basement strengthened. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 5.4 m / total 8.0 m from form stories + photo proportion.
Palette wall [0.8, 0.74, 0.64, 1] / roof [0.46, 0.43, 0.4, 1] / accent [0.34, 0.29, 0.24, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001139 Elliott, S. T., House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: stone-column porch should wrap 3/4 around house, modelled front only
footprintProblem: none

## Critique
Octagonal SE turret with conical roof, stone raised basement and Craftsman gable are distinctive and present; triplet/6/1 window rhythm generic. Wraparound porch, cut-wood rails, vent slots and uncoursed rock wall missing. Assumptive match identity held.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: assumptive match identity held and side walls/triplet rhythm remain generic under a dominant roof
footprintProblem: none

### Critique
Stone-column porch wrapped front and both sides (3/4 wrap) with decks, shed roofs, stone columns and cut-wood rails, triplet rhythm, gable vent slots and strengthened rock basement address the largest discrepancy. Octagonal SE turret with conical roof and Craftsman gable remain distinctive; uncoursed rock wall is still banding.

### Regression / detail check
Vs stage-3: porch wrap is documented improvement, windows regular. Turret/porch silhouette checked—conical turret roof is not a spire error; side porch roofs are plain but evidence-based.
