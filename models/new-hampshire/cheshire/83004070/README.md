---
nrhp_ref: 83004070
name: Richardson, Abijah, Sr., Homestead
state: new-hampshire
county: cheshire
city: Dublin
address: Hancock Rd.
gers_id: 73080d98-4c7b-4a5f-817f-185fac67fb06
overture_version: 4
status: held
lon: -72.0015312
lat: 42.9130068
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004070
sculpt: sculpt.py
anchor:
  lon: -72.0015312
  lat: 42.9130068
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006ae7ea7d190052c0d509c3dbde7445408229b979190052c0a06cca15de74454052b9895a1a0052c0a671b90bde7445407b212e4a1a0052c0ef9fb82ddb7445409bd07f6a170052c05a0ef450db74454059260d7f170052c0b2bd16f4de7445406ae7ea7d190052c0d509c3dbde744540
  bbox:
  - -72.0016085
  - 42.9129388
  - -72.0014292
  - 42.913054
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-7): Chosen 73080d98 v4 score19.4 dist20.6m
  area162.2m2; nearest defensible <=25m, stepped footprint fits house-sheds-barn complex.
  Assumptive identity_held (no road/name evidence in tranche). Anchor = footprint
  ring vertex-mean (-72.0015312, 42.9130068), never... footprint fit 3 (JUDGE, mean
  3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-7): Chosen 73080d98 v4 score19.4
    dist20.6m area162.2m2; nearest defensible <=25m, stepped footprint fits house-sheds-barn
    complex. Assumptive identity_held (no road/name evidence in tranche). Anchor =
    footprint ring vertex-mean (-72.0015312, 42.9130068), never... footprint fit 3
    (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004070 — Richardson, Abijah, Sr., Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Large white frame central-chimney Late Georgian house with attached sheds and large barn; small 9/6 windows, corner pilasters, wide cornice, Greek Revival updating; 5-bay 1st story with 3 bays above; small 1-story ell on north; 1-story sheds on east connect to 2-story clapboarded barn, 6/6 windows, gable end and central door facing road. Photo 1 viewed: white 2-story house left, low sheds centre, barn right with large central opening, road in front.

## Match decision

Chosen 73080d98 v4 score19.4 dist20.6m area162.2m2; nearest defensible <=25m, stepped footprint fits house-sheds-barn complex. Assumptive identity_held (no road/name evidence in tranche).
Anchor = footprint ring vertex-mean (-72.0015312, 42.9130068), never the NRHP point [-72.00117915199996, 42.913070908000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 5.6m/total 8.2m house (barn 4.2/7.0m, sheds 2.7-3.1m) from 2-story form + photo. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: house compressed, barn dominant, shed link 1.2m, north ell missing): house widened to 8.4m 5-bay front, shed link 2.4m, barn narrowed/lowered subordinate, 1-story north ell added, central chimney brick accent; window rhythm kept regular.

## Judge reviews

# Judge review — 83004070 Richardson, Abijah, Sr., Homestead
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: 5-bay house front compressed into 6.8m while barn dominates and shed connector is 1.2m wide; rebalance house/sheds/barn proportions and add north ell.
footprintProblem: complex
Text/photo: large white central-chimney Late Georgian house, 5-bay first story/3 above, corner pilasters, wide cornice, north ell, east sheds to 2-story barn with gable/central door to road. Model includes pilasters, cornice, central chimney and barn door, windows regular. House width is compressed, barn over-dominant, shed link implausibly narrow, north ell missing, chimney white. Stepped footprint at 20.6m fits complex in outline but proportions do not.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Barn remains deep/dominant beside the 8.4m house and central chimney accent is dark green-black, not brick; verify house-sheds-barn complex identity.
footprintProblem: complex
Improvement vs prior 3.00: house widened to regular 5-bay/3-above front, shed link widened to 2.4m, barn narrowed/lowered and north ell added.
No opening regression: pilasters, wide cornice and barn central door retained; proportions/materials still below pass.
