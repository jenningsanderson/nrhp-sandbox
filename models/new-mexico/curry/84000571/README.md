---
nrhp_ref: '84000571'
name: Hotel Clovis
state: new-mexico
county: curry
city: Clovis
address: 210 Main St.
gers_id: ae8582b9-9210-48ff-9c76-4a5fb5fdb796
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.21520145
lat: 34.3998542
eave_height_m: 29.0
total_height_m: 31.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000571
sculpt: sculpt.py
anchor:
  lon: -103.21520145
  lat: 34.3998542
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca970634c7cd59c0e1f890a6303341400554933bc7cd59c0e96b4c3e2c334140d74e9484c4cd59c03132b7312c3341409b92077dc4cd59c029bffb9930334140ca970634c7cd59c0e1f890a630334140
  bbox:
  - -103.2152852
  - 34.3997862
  - -103.2151177
  - 34.3999222
publishable: false
footprint_problem: too-small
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
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000571 — Hotel Clovis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1931 nine-story guest-room tower, buff brick street facades and red-brick rear, grey terrazzo/cast-stone first floor, casement/fixed windows and transommed doors, entry hoods, 3/2 double-hung windows above, Art Deco relief panels, fire escapes, vertical HOTEL CLOVIS sign and lower service masses.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 1: GERS `ae8582b9-9210-48ff-9c76-4a5fb5fdb796` v2, score 31.4, dist 8.6 m, area 227.6 m², sources Esri Community Maps, Microsoft ML Buildings; candidate 0: GERS `f861a5bf-acf4-40c7-9ae6-bcf312be76ee` v1, score 31.5, dist 8.5 m, area 107.3 m², sources Esri Community Maps; candidate 2: GERS `2a48cb94-121e-4ea3-81d2-dcda249301ce` v1, score 19.4, dist 20.6 m, area 152.1 m², sources Esri Community Maps.

Fragmented-footprint match: candidate 1, the 15.2x14.9 m block, is identified as the nine-story tower; candidates 0 and 2 north are included only as lower fragmented service masses. Nearest fragment was not used as primary.

Anchor = primary footprint ring vertex-mean (-103.21520145, 34.3998542), never the NRHP point
(-103.21515451799996, 34.400007008000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 29.0 m / total 31.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Fragmented annex footprints float detached; tower fenestration is two sparse bays versus dense casements, fire escapes/Deco relief/sign absent.

Stage-5 changes: tower windows added to east/north faces all eight upper floors; Deco relief piers on street faces; fire-escape platforms/rails; enlarged vertical HOTEL CLOVIS sign with letter panels; cast-stone first-floor band; service annexes given regular openings, doors and parapets; buff brick. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Vertical HOTEL CLOVIS sign enlarged with large pale letter panels, Deco relief piers and spandrel panels projected on street faces, fire escapes given diagonal stair runs between platforms, annexes tied to the tower with connecting low links and regular openings so they read as one complex. Split footprint remains; annexes are within their own footprints. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: fragmented/disjoint Overture footprints; annex identity provisional. Lower service-mass identity/connection is provisional; sign lettering simplified.

## Judge reviews

None yet — awaiting independent judge.
