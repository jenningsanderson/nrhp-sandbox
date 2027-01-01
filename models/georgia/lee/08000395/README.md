---
nrhp_ref: 08000395
name: Leesburg Depot
state: georgia
county: lee
city: Leesburg
address: 106 Walnut Ave. N.
gers_id: dfaa94fc-7720-472e-af78-684e7f26fc93
overture_version: 2
status: finished
held_reason: null
lon: -84.172278
lat: 31.7327195
eave_height_m: 3.7
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000395
sculpt: sculpt.py
anchor:
  lon: -84.172278
  lat: 31.7327195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000f812381060b55c09240834d9dbb3f406d3b6d8d080b55c0168733bf9abb3f40f16778b3060b55c0dd0720b589bb3f4092ad2ea7040b55c059c16f438cbb3f400f812381060b55c09240834d9dbb3f40
  bbox:
  - -84.172397
  - 31.73257
  - -84.172159
  - 31.732869
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000395 — Leesburg Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

c.1895 one-story rectangular board-and-batten depot painted barn red/white trim, gable metal roof, 6/6 wood windows, freight+passenger doors, projecting ticket bay on rail side with small cross-gable, sliding freight doors, loading platform, south entrance two doors, decorative trusswork under gable peak, brick knee wall. Photos PDF NOT digitized (placeholder) - text-only.

## Match decision

Chosen GERS `dfaa94fc-7720-472e-af78-684e7f26fc93` v2, score 90.0, dist 0.0 m,
area 386.3 m², margin 74.4 over next candidate, evidence ['point-in-footprint', 'dist 0.0m'],
candidate name None. Anchor = footprint ring vertex-mean (-84.17227800, 31.73271950),
never the NRHP point [-84.17232521799997, 31.73285171300006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.7×12.6 m frame (u at -69.6°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): rebuilt east facade (2 sliding freight doors, glazed 4-window ticket bay, 1 waiting window) and west facade (3 large doors + 1 window) per Section 7; brick knee wall and gable-plane trusswork. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 3.7 m / total 5.8 m. Gaps/inference: Text-only (Photos not digitized); rail-side assumed +v; platform extent inferred.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 08000395 Leesburg Depot (lee County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Section 7 viewed; Photos PDF not digitized (placeholder) - text-only judging; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: East/west facade openings are wrong: solid ticket bay with no bay windows, and the west freight doors are modelled mostly as windows.
footprintProblem: none

## Critique

Massing/roof: one-story rectangular depot with gable metal roof and projecting ticket bay is the right form, though the roof reads steep and the bay is a solid block. Openings/bays: Section 7 gives east (rail) facade two sliding freight doors, a four-window ticket bay extending ~4 ft, and one waiting-room window, and west facade three large doors plus one window; the model instead puts four windows + two doors on the front plane and four windows + one door at the back, with no windows on the bay itself. South-end two doors are present. Features: platforms both sides and front brackets help, but decorative gable trusswork is misplaced as end boxes, and brick knee wall, cross-gable over the ticket bay, shutters and sign are missing. Materials/color: barn-red board-and-batten spec with white trim and metal roof matches the text. Footprint fit: rectangular footprint, point-in, 386 m2, model rectangle agrees; bay/platform project modestly beyond it.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Openings are regular but regularity is not evidence here - counts per facade contradict Section 7. Silhouette: cross-gable over ticket bay missing. Fix first: rebuild east/west openings per Section 7 and glaze the ticket bay.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Steep, dominant gable roof and small ticket bay; shutters/sign missing (text-only evidence).
footprintProblem: none

Critique: Section 7 facades now correct: east 2 sliding freight doors, glazed 4-window ticket bay (2 front + 2 side), 1 waiting window; west 3 large doors + 1 window; south 2 doors. Brick knee wall, gable-plane trusswork, platforms and brackets present. Barn-red/white/metal palette correct. Rectangular point-in footprint fits.

Regression/detail check: Regression vs stage-3: wrong east/west openings and solid bay fixed, no complexity added without text support. Window/door regularity matches documented counts; cross-gable over bay present but small, trusswork simplified.
