---
nrhp_ref: '96000266'
name: Roosevelt School
state: new-mexico
county: sandoval
city: Bernalillo
address: Calle Malinche
gers_id: 6203d9f5-44c1-4884-9992-143b8c710474
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; provisional identity/orientation; footprint may be part of
  complex
lon: -106.5517285
lat: 35.304401
eave_height_m: 4.4
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000266
sculpt: sculpt.py
anchor:
  lon: -106.5517285
  lat: 35.304401
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065deaaeb50a35ac0b91caf40f4a64140b4af3c484fa35ac0ef91cd55f3a641404f04711e4ea35ac0ecc1a4f8f8a641400133dfc14fa35ac0b64c86e3f9a6414065deaaeb50a35ac0b91caf40f4a64140
  bbox:
  - -106.551814
  - 35.304301
  - -106.551643
  - 35.304501
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; provisional identity/orientation; footprint may be part of
    complex
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000266 — Roosevelt School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

One-story plus basement flat-roof Spanish-Pueblo Revival school, cream stucco over adobe, vigas, south symmetrical facade, grouped 6/6 windows flanking double doors/transom, large concrete porch with parallel steps and stepped walls, four classrooms along south side, rear additions.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `6203d9f5-44c1-4884-9992-143b8c710474` v2, score 36.9, dist 3.1 m, area 195.9 m², sources OpenStreetMap, Microsoft ML Buildings.

Top candidate score 36.9, 3.1 m; 20.1x9.6 m rectangle can fit four-classroom block. Rejected huge 1811.6 m2 school-complex candidate. Identity/orientation provisional.

Anchor = primary footprint ring vertex-mean (-106.5517285, 35.304401), never the NRHP point
(-106.55164382899994, 35.30438996000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 71° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.4 m / total 5.1 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Identity/orientation provisional; grouped 6/6 classroom windows, vigas and large concrete porch/stepped walls absent or misplaced.

Stage-5 changes: four grouped 6/6 classroom window groups with lintels flanking double doors/transom; protruding viga row; enlarged concrete porch with stepped side walls; segmented flat roof and parapet; cream stucco. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Grouped 6/6 windows rebuilt as rectangular sash panels with pale muntin grids and lintels (blue triangular fragments covered), double doors/transom enlarged, vigas enlarged, stepped porch walls/steps projected. Identity/orientation remains provisional (wrong-identity footprint flag unchanged); no footprint change. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: provisional identity; may be only part of school complex. Facade orientation and whether footprint is whole historic school remain provisional.

## Judge reviews

None yet — awaiting independent judge.
