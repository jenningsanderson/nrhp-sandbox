---
nrhp_ref: '06000150'
name: Bowlin's Old Crater Trading Post
state: new-mexico
county: cibola
city: Bluewater
address: 7650 Frontage Rd.
gers_id: e0918364-d3f6-4fed-a7b1-1ee273c7d755
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.987255
lat: 35.284068
eave_height_m: 3.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000150
sculpt: sculpt.py
anchor:
  lon: -107.987255
  lat: 35.284068
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004888f2052dff5ac07d3d5fb35ca441406c5ed5592dff5ac0bef8a23d5ea44140b75f3e5931ff5ac09599d2fa5ba4414094895b0531ff5ac055de8e705aa441404888f2052dff5ac07d3d5fb35ca44140
  bbox:
  - -107.987387
  - 35.28401
  - -107.987123
  - 35.284126
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000150 — Bowlin's Old Crater Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1954 one-story concrete-block/adobe trading post, stucco, sloping rolled-asphalt roof, long road facade with multiple entrances/windows, painted signs/murals, exposed rafters, rear wings and chimney.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `e0918364-d3f6-4fed-a7b1-1ee273c7d755` v4, score 21.6, dist 18.4 m, area 131.2 m², sources Microsoft ML Buildings.

Assumptive nearest/road match: 18.4 m from NRHP point on Frontage Rd.; no competing named candidate. Footprint is the long main block only.

Anchor = primary footprint ring vertex-mean (-107.987255, 35.284068), never the NRHP point
(-107.98700718299995, 35.28425026300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 19° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 3.6 m / total 4.1 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Seven facade murals/painted signage absent; regularised windows/door do not match south/north wing entrances in Sec.7/photos, and rear wings are invented within a main-block-only footprint.

Stage-5 changes: removed invented rear wing inside main-block footprint; south-wing two entrances + north-wing central entrance with grouped windows; seven mural panels with diamond motifs as geometry replacing teal sign slab; warm stucco. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Seven facade murals rebuilt full-height between piers with large stepped-diamond motifs in alternating teal/cream, then entrances and windows re-asserted in front of the mural field so the road facade reads as painted trading post, not token teal strips. Rear wings remain outside the too-small main-block footprint and are not invented. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: main-block-only footprint; rear wings largely missing. Rear-wing extent and mural lettering are simplified; identity is assumptive, not name-confirmed.

## Judge reviews

None yet — awaiting independent judge.
