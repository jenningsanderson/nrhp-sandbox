---
nrhp_ref: 80000306
name: Samuel Tenney House
state: new-hampshire
county: rockingham
city: Exeter
address: 65 High St.
gers_id: c7dcd8c1-b8df-43fe-b7a5-87f08277e5f6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -70.9395843625
lat: 42.9804890875
eave_height_m: 7.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000306
sculpt: sculpt.py
anchor:
  lon: -70.9395843625
  lat: 42.9804890875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000efc682c220bc51c0229ffc82827d4540068ab37d23bc51c0f37684d3827d4540ee5eee9323bc51c0d607ed30817d45400c337e2b23bc51c0b28d2e25817d4540be7e2d5423bc51c0488787307e7d4540483dfa1521bc51c0ef2719ef7d7d4540c070f8ee20bc51c06b3d8dc5807d4540cb7ad6da20bc51c0acfe08c3807d4540efc682c220bc51c0229ffc82827d4540
  bbox:
  - -70.9396715
  - 42.9804057
  - -70.9394995
  - 42.980555
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000306 — Samuel Tenney House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge; identity assumptive (reassigned by size/complex convergence). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1798 two-story frame house, front block 22x48ft five-bay facade, central Doric-pedimented projecting doorway, partial third story/clerestory 22x30ft over central three bays with closed-pediment gable + arched attic window, low hip roofs with lattice balustrades/urn finials over outer bays, end-wall chimneys, corner pilasters; 1893 rear two-story wing 30x22ft with porches. Photo 1 viewed (facade + east end + wing).

## Match decision

REJECTED top 6bd6113c 41.0m2 dist10.0 (far too small, outbuilding) and 5cbe4be1 128.8m2 dist11.7 east (neighbour/partial, no clerestory complex). Chosen c7dcd8c1 v2 score25.4 dist14.6m area185.0: north strip 13.6x5.5m = front block 48x22ft, south block = rear wing+porches - size/complex convergence, assumptive flagged.
Anchor = footprint ring vertex-mean (-70.9395844, 42.9804891), never the NRHP point
(-70.93933759799995, 42.980406550000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at -4.5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 7.0m two stories; total 12.0m clerestory ridge from photo; Overture height 8.55m between eave and ridge, corroborating scale. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Lattice balustrades with urn finials added over both outer-bay hip roofs (front, outer and rear edges); projecting Doric-pedimented doorway rebuilt with paired columns, pilasters, entablature and triangular pediment, door left visible; front block widened to 48ft (14.4m); rear wing lowered so it no longer dominates. Judge 3/3/2/3/3=2.8 HELD, complex footprint.

## Judge reviews

# Judge review — 80000306 Samuel Tenney House
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Add the lattice balustrades with urn finials over both outer-bay hip roofs and model the projecting Doric-pedimented doorway properly.
footprintProblem: complex
Clerestory over the central three bays, low outer hip roofs, end chimneys and rear wing are recognisable against Photo 1.
Five-bay facade and three clerestory windows are present, but the rear wing dominates the render and the front block is narrower than 48x22ft.
Signature lattice balustrades, urn finials and lattice porch work are missing; doorway is a plain trim block, not a Doric pediment.
Grey clapboard/white trim is plausible; match is assumptive by complex/size convergence, not proven.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Rear wing still dominates foreground views and end chimneys render white; identity assumptive
footprintProblem: complex
Improvement vs prior 2.8: lattice balustrades with urn finials now over both outer-bay hip roofs, projecting Doric-pedimented doorway rebuilt with columns/pilasters, front widened to 48ft, rear wing lowered.
Clerestory, five-bay facade and three clerestory windows retained regular; added complexity is documented, no regression.
Grey-blue clapboard/white chimneys and complex assumptive footprint keep it below bar.
