---
nrhp_ref: '93001211'
name: Evans, Greene, Garage
state: new-mexico
county: torrance
city: Moriarty
address: Jct. of Broadway and Rt. 66, NW corner
gers_id: 09b6dde1-f3a2-45b0-a9b2-4d648740933f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.05055
lat: 35.005368833333335
eave_height_m: 4.2
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001211
sculpt: sculpt.py
anchor:
  lon: -106.05055
  lat: 35.005368833333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009a7d1ea33c835ac0a69bc420b080414088122d793c835ac0e065868db28041409e060c923e835ac0a43330f2b2804140925852ee3e835ac03c4d66bcad804140d717096d39835ac0014f5ab8ac804140f530b43a39835ac05feffe78af8041409a7d1ea33c835ac0a69bc420b0804140
  bbox:
  - -106.050716
  - 35.005271
  - -106.050368
  - 35.005461
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001211 — Evans, Greene, Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

One-story stucco-over-concrete-block garage, flat asphalt roof, mixtilinear parapet, west service bay with overhead door, curved southeast corner with large fixed window, infilled second service bay, office door east.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `09b6dde1-f3a2-45b0-a9b2-4d648740933f` v2, score 90.0, dist 0.0 m, area 392.3 m², Overture name "JR's Tire & Auto Parts", sources OpenStreetMap, Microsoft ML Buildings.

Point-in-footprint, score 90; Overture name JR's Tire & Auto Parts is the same building in later use.

Anchor = primary footprint ring vertex-mean (-106.05055, 35.005368833333335), never the NRHP point
(-106.05066513199995, 35.00537695100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -6° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 4.2 m / total 5.1 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Service bays/overhead door, curved SE corner with large fixed window and mixtilinear parapet are absent; floating slab artifact beside building.

Stage-5 changes: floating pump-island slab removed; curved SE corner cylinder with large fixed windows and mullions; west overhead door with slats; infilled second bay with two small windows; mixtilinear parapet stepped profile; sign letter bars. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Curved SE corner enlarged with a taller curved wall and large fixed windows wrapping both faces with bold mullions, west overhead door enlarged with panel grid, mixtilinear parapet steps raised and capped in trim, sign band enlarged with thick letter bars. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: irregular footprint simplified to rectangle. Curved corner is approximated; sign lettering not modelled.

## Judge reviews

None yet — awaiting independent judge.
