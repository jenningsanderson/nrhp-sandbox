---
nrhp_ref: '95001451'
name: Santa Fe Passenger Depot--Clovis
state: new-mexico
county: curry
city: Clovis
address: 221 W. First St.
gers_id: 27d97099-e046-4989-b792-22179d108214
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.207657575
lat: 34.397821199999996
eave_height_m: 4.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001451.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001451.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001451
sculpt: sculpt.py
anchor:
  lon: -103.207657575
  lat: 34.397821199999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006d7940344ecd59c00b822271ea32414083d4377a46cd59c017789384e93241409be8f35146cd59c0c225112bed324140ba2d910b4ecd59c0b62fa017ee3241406d7940344ecd59c00b822271ea324140
  bbox:
  - -103.2078982
  - 34.3977514
  - -103.207417
  - 34.397891
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001451 — Santa Fe Passenger Depot--Clovis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1907 two-story Spanish Mission Santa Fe passenger depot, taupe stucco over concrete, dark-brown trim, red tile roofs with wide overhangs on arched supports, double arched windows at ends, tall trackside windows/doors, trapezoidal bay, second-story living quarters with symmetrical windows, CLOVIS letters on end walls.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `27d97099-e046-4989-b792-22179d108214` v1, score 90.0, dist 0.0 m, area 539.2 m², sources Esri Community Maps.

Point-in-footprint, score 90; long footprint fits depot and platform roof extent.

Anchor = primary footprint ring vertex-mean (-103.207657575, 34.397821199999996), never the NRHP point
(-103.20775066899995, 34.39777970100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -4° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.6 m / total 9.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Arched end windows/breezeway supports, trapezoidal bay and CLOVIS lettering absent; red roof planes warped, second-storey quarters weak.

Stage-5 changes: double arched end windows both ends; breezeway columns with arch blocks under wide eaves both faces; trapezoidal bay prism with windows both storeys; CLOVIS letter bars on end sign bands; ridge cap; taupe stucco/red tile. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Arched end windows enlarged with pale surrounds, CLOVIS lettering rebuilt large on both end walls over projecting sign bands, red-tile roof planes given ridge/hip caps and eave trim so planes read clean (not warped), breezeway arched supports enlarged. Platform-inclusive footprint remains too-big; depot is the legible portion. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: platform/roof overhang included in footprint extent. Arched breezeway supports and lettering simplified.

## Judge reviews

None yet — awaiting independent judge.
