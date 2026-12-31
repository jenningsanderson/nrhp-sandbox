---
nrhp_ref: '02001550'
name: Clayton Public Library
state: new-mexico
county: union
city: Clayton
address: 116 Walnut St.
gers_id: e08d235b-befc-4a29-beb4-b1d4e12f7725
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.18296405000001
lat: 36.45092975
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001550
sculpt: sculpt.py
anchor:
  lon: -103.18296405000001
  lat: 36.45092975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d93d1e9fb5cb59c0f75965a6b43942402726b90db4cb59c0d37d4adfb5394240264e93beb5cb59c029b16b7bbb394240d865f84fb7cb59c04d8d8642ba394240d93d1e9fb5cb59c0f75965a6b4394240
  bbox:
  - -103.1830635
  - 36.4508255
  - -103.1828646
  - 36.451034
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001550 — Clayton Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1938-39 WPA Pueblo Revival library, two stories over raised basement, 69x32 ft, flat roof/parapet, light-brown stucco, blue wood, principal facade on NW short end, lower projecting entry section with recessed double doors, three windows above, vigas over entry lintel, 12/12 windows.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `e08d235b-befc-4a29-beb4-b1d4e12f7725` v2, score 61.9, dist 3.1 m, area 206.6 m², Overture name 'Clayton Public Library', sources OpenStreetMap, Microsoft ML Buildings.

Exact name, score 61.9, 3.1 m; nomination dimensions match 21.1x9.5 m footprint.

Anchor = primary footprint ring vertex-mean (-103.18296405000001, 36.45092975), never the NRHP point
(-103.18285286499997, 36.45090424000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 116° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 7.6 m / total 8.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Principal NW short-end facade with lower projecting entry, vigas and three upper windows is not legible; blue windows are sparse on long sides.

Stage-5 changes: principal NW short-end facade: protruding viga ends, recessed double doors with steps, three upper windows with lintels, stepped entry parapet; denser regular blue-wood windows both long sides and basement; segmented flat roof/parapet; light-brown stucco. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Principal entry given hierarchy: deep blue lintel beam, much larger viga ends, stucco entry piers framing split double doors with transom and wider steps; solid blue upper/side window panels broken into 12/12 sash grids with pale mullions so they no longer read as oversized slabs or triangles. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: none identified. Basement exposure varies by grade and is simplified.

## Judge reviews

None yet — awaiting independent judge.
