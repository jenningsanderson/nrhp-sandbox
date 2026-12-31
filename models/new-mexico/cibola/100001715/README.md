---
nrhp_ref: '100001715'
name: Charley's Automotive Service
state: new-mexico
county: cibola
city: Grants
address: 1310 W. Santa Fe Ave.
gers_id: 3cb0da4e-49e6-49aa-8239-86ee1871e2fe
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.8639024625
lat: 35.1554132375
eave_height_m: 3.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001715
sculpt: sculpt.py
anchor:
  lon: -107.8639024625
  lat: 35.1554132375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002d0cec8c4af75ac0d3e3ada9e29341408de9ae9149f75ac0805b1c3ae293414028b110c248f75ac05a2bda1ce79341400a7ec0a849f75ac048783183e79341403fa88b144af75ac020bd3cf8e4934140e6cfb7054bf75ac0f6c7c562e5934140984979524bf75ac09d6e8f94e39341407bd745764af75ac098df6932e39341402d0cec8c4af75ac0d3e3ada9e2934140
  bbox:
  - -107.8639723
  - 35.1553414
  - -107.8638158
  - 35.1555027
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001715 — Charley's Automotive Service

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Pumice-block automotive complex: service building with stepped parapet and two red corrugated sliding doors facing W. Santa Fe Ave., Star Cafe to the east with centered door flanked by windows and stepped parapet; Diaz House and sheds behind.

Nomination availability: Photos PDF not digitized; photos embedded in Text PDF and viewed there. Mapillary not used for this model.

## Match decision

candidate 0: GERS `3cb0da4e-49e6-49aa-8239-86ee1871e2fe` v4, score 27.5, dist 12.5 m, area 125.5 m², sources Microsoft ML Buildings; candidate 2: GERS `fe53bcd2-9645-4d9e-8661-80c5eb54f843` v4, score 22.2, dist 17.8 m, area 56.9 m², sources Microsoft ML Buildings.

Complex match: primary candidate 0 is the service building; candidate 2, 18 m east, is modelled as the Star Cafe. Diaz House/sheds are flagged, not modelled.

Anchor = primary footprint ring vertex-mean (-107.8639024625, 35.1554132375), never the NRHP point
(-107.86374999999998, 35.15559700000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 3.8 m / total 4.6 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Diaz House and both sheds omitted from a five-building complex; Star Cafe/service parapets and boarded openings are flattened.

Stage-5 changes: Diaz House L-plan and both sheds added behind commercial pair; red corrugated sliding doors with slats; stepped parapets both fronts; Star Cafe sign panel with letter bars; pumice-block colour. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Diaz House and sheds differentiated from generic boxes: house given pitched roof planes, porch, door/window rhythm and chimney; large shed given sliding-door front and shed roof overhang; small shed given door and roof cap. Service building red sliding doors and Star Cafe sign enlarged with letter bars. Only two footprints anchor the five-building complex (too-small), subdivision remains provisional. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: complex; house and sheds omitted. Diaz House and sheds omitted; painted lettering simplified to sign bands.

## Judge reviews

None yet — awaiting independent judge.
