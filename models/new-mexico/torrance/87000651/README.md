---
nrhp_ref: '87000651'
name: Mountainair Municipal Auditorium
state: new-mexico
county: torrance
city: Mountainair
address: SW corner of Roosevelt Ave. and Beal St.
gers_id: ce23ef1e-03f4-4bd6-910a-4d37edb7eca8
overture_version: 1
status: finished
held_reason: null
lon: -106.2435503
lat: 34.52129815714286
eave_height_m: 8.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000651
sculpt: sculpt.py
anchor:
  lon: -106.2435503
  lat: 34.52129815714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000001c61acca998f5ac0994c7045bd424140b12083cb998f5ac011b11c7cbc42414099deb4cf998f5ac04f0fc0bcb64241400143a044958f5ac0ead385b3b6424140a3885638938f5ac0021654afb6424140e449d235938f5ac083161230ba424140260b4e33938f5ac04c530438bd4241401c61acca998f5ac0994c7045bd424140
  bbox:
  - -106.2437629
  - 34.5212001
  - -106.2433594
  - 34.5214011
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000651 — Mountainair Municipal Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1934-36 two-story rough ashlar sandstone auditorium, 72x120 ft, flat/parapet roof, engaged pilasters along sides, front entrance defined by stepping pilasters, recessed entry/ticket booth, small square windows at two levels, rear smokestack.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `ce23ef1e-03f4-4bd6-910a-4d37edb7eca8` v1, score 90.0, dist 0.0 m, area 819.2 m², Overture name 'Dr. Robert J. Saul Recreation Center', sources OpenStreetMap.

Point-in-footprint, score 90; Overture name Dr. Robert J. Saul Recreation Center is the renamed auditorium. Nomination dimensions match footprint.

Anchor = primary footprint ring vertex-mean (-106.2435503, 34.52129815714286), never the NRHP point
(-106.24347982599994, 34.52123396500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 8.5 m / total 9.6 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Rough ashlar sandstone, engaged/stepping pilasters and recessed entry/ticket booth are not legible; beige walls and sloped roof plane contradict photos.

Stage-5 changes: rough ashlar sandstone colour/texture; wider engaged pilasters both long sides; four stepping entry pilasters; recessed entry panel, ticket booth and steps; small square windows at two levels incl. ends; segmented flat roof with parapet. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Recessed entry/ticket booth rebuilt at facade scale: deep entry recess with paired doors and transom, projecting ticket booth with large glazed front and cap, stepping pilasters projected further with trim caps, and a sign band over the entry. Closest to PASS; entry hierarchy was the remaining defect. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: side additions/notch simplified. Smaller city-hall/police side addition is not separately modelled.

## Judge reviews

None yet — awaiting independent judge.
