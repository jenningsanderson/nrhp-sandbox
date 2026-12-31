---
nrhp_ref: 83004020
name: Eveleth Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Burpee Rd.
gers_id: f497e145-ca42-4c00-aa5f-d58ab34cd147
overture_version: 4
status: finished
held_reason: null
lon: -72.07315816666667
lat: 42.872240500000004
eave_height_m: 3.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004020
sculpt: sculpt.py
anchor:
  lon: -72.07315816666667
  lat: 42.872240500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000465f419ab10452c0e162450da66f454076e3dd91b10452c0e88711c2a36f45401f82aad1ab0452c029779fe3a36f4540f0fd0ddaab0452c069fe98d6a66f454024f1f274ae0452c0c806d2c5a66f45403c33c170ae0452c052d66f26a66f4540465f419ab10452c0e162450da66f4540
  bbox:
  - -72.07334
  - 42.872185
  - -72.072987
  - 42.872279
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 83004020 — Eveleth Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

c.1822-23 1.5-story clapboard center-chimney Cape Cod farmhouse, 6/6 windows, doorway with sidelights in asymmetric 5-bay facade; 1981 west addition: 1-story wing + 1.5-story garage (gable facing south), gable roofs, clapboard, 6/6+9/6, transomed doorway, solar greenhouse along south wall of connecting wing, solar roof ventilators. Photo viewed (snow): main cape right, greenhouse centre, garage gable left.

## Match decision

Chosen GERS `f497e145-ca42-4c00-aa5f-d58ab34cd147` v4, score 35.8, dist 4.2 m,
area 247.6 m². confident: score 35.8 with margin, 4.2m, 247.6m2 E-W outline converges with Cape + 1981 west wing/garage; Burpee candidate 194.8m rejected (that is 83004014).
Anchor = footprint ring vertex-mean (-72.07315816666667, 42.872240500000004), never the NRHP point
(-72.07293668999995, 42.87224855800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°),
   roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: chimneys, porch/pergola/verandah, bands, steps as documented.

Eave 3.4m/total 6.6m main Cape from form+photo; Overture height 7.39m broadly consistent, not used directly. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.40, materials 2): white clapboard walls, brick accent for centre chimney/garage doors/sash, dark glazing (roof mat, 4-material palette limit) reserved for solar greenhouse/ventilator only; wing + garage fenestration added. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004020 Eveleth Farm
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 4/3/4/2/4 = 3.40
Final scores: 4/3/4/2/4 = 3.40
Verdict: HELD
Largest discrepancy: Recolour accent: white clapboard walls and brick chimney/garage doors, reserving blue-green glazing only for the solar greenhouse.
footprintProblem: none
Inventory/photo: 1.5-storey centre-chimney Cape, asymmetric five-bay 6/6 facade, sidelight door, 1981 one-storey wing and 1.5-storey south-gabled garage, solar greenhouse/ventilators. Model massing and sequence Cape-wing-garage are recognisable and footprint is confident. Wing/garage fenestration is sparse. Materials fail: tan walls and blue accent chimney, garage doors, greenhouse and ventilator contradict white clapboard/brick. Fix palette and add wing windows to pass.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Solar greenhouse reads as solid dark glazing block; add framing/transparency if revisited.
footprintProblem: none
Palette defect fully fixed: white clapboard, brick centre chimney/garage doors/sash, dark glazing reserved for greenhouse/ventilator; blue-green accent gone. Wing and garage fenestration added without breaking regular Cape five-bay rhythm or Cape-wing-garage sequence. Clear improvement from prior 3.40, no regression.
