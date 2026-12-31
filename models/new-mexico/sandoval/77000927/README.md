---
nrhp_ref: '77000927'
name: Our Lady of Sorrows Church
state: new-mexico
county: sandoval
city: Bernalillo
address: U.S. 85
gers_id: 2867319f-0486-4730-bc75-27a3fc8f1040
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.54732737500001
lat: 35.31529638
eave_height_m: 6.1
total_height_m: 18.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000927.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000927.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000927
sculpt: sculpt.py
anchor:
  lon: -106.54732737500001
  lat: 35.31529638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000003123bc3d08a35ac0d68228a95da84140c06a76ee07a35ac0ff9f79ef5ea84140013dc38a09a35ac0e19a3bfa5fa84140304b96ee09a35ac094a707605ea84140a7c013c40aa35ac0ed629ae95ea841401ec3633f0ba35ac030a017ee5ca8414030ecd56c0aa35ac06ca45b655ca84140b3f803d40aa35ac03df8e4bc5aa841403d86223809a35ac05bfd22b259a84140a8531edd08a35ac0a8c244285ba84140c1b865d105a35ac03efe1c3059a84140a488b1f105a35ac062c092ab58a84140a4b95f4f05a35ac02075e04158a8414086167e1505a35ac0a93e462f59a84140c2e9132f05a35ac0b576363f59a84140ecde8ac404a35ac0c6dbeff55aa84140da73999a04a35ac02be917db5aa8414010cf126404a35ac03c3a64b95ba8414027e0320205a35ac02a87bb1f5ca8414015d1652005a35ac0484442a55ba841403123bc3d08a35ac0d68228a95da84140
  bbox:
  - -106.5475615
  - 35.3151934
  - -106.547143
  - 35.315429
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000927 — Our Lady of Sorrows Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1857 adobe cruciform church, 120x65 ft, brown stucco, east facade twin towers with steep pyramid/spire roofs and crosses, Gothic arched belfry windows, central gable/pediment, round window, double doors, tall narrow Gothic side windows, transept windows, 20 ft walls.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `2867319f-0486-4730-bc75-27a3fc8f1040` v2, score 39.3, dist 0.7 m, area 435.8 m², Overture name 'Santuario de San Lorenzo', sources OpenStreetMap, Microsoft ML Buildings.

Score 39.3, 0.7 m; Overture name Santuario de San Lorenzo differs, but nomination dimensions match footprint, so treated as same/renamed church and flagged.

Anchor = primary footprint ring vertex-mean (-106.54732737500001, 35.31529638), never the NRHP point
(-106.54734349599994, 35.31535419000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 159° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 6.1 m / total 15.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Twin towers are squat with pyramid caps rather than steep spires; central gable/round window and Gothic belfry windows weak, facade has a gap-like recess.

Stage-5 changes: twin towers given steep narrow spires with raised crosses and cornices; central gable stepped up with larger round window; Gothic belfry windows enlarged and added to tower sides; facade recess filled; transept Gothic windows; brown stucco. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Central gable raised and widened with a large round window and cross, Gothic belfry openings enlarged on tower fronts and sides with pale surrounds, towers given cornices and taller spire bases so they read less squat, nave buttress piers added between Gothic windows. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: name discrepancy; cruciform footprint simplified. Later roof/tower history follows nomination photos; apse/transept subdivision approximate.

## Judge reviews

None yet — awaiting independent judge.
