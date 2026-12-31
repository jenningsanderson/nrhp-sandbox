---
nrhp_ref: 77000164
name: Nettleton House
state: new-hampshire
county: sullivan
city: Newport
address: 26--30 Central St.
gers_id: 3cd59209-6fa5-4055-9ad8-070e5393731b
overture_version: 2
status: finished
lon: -72.171603525
lat: 43.364465275
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000164
sculpt: sculpt.py
anchor:
  lon: -72.171603525
  lat: 43.364465275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aa59b109fa0a52c0aaa56f88a7ae4540739cdb84fb0a52c00fdb711ea9ae4540a8363811fd0a52c03461a010a6ae45401494a295fb0a52c03b6cc779a4ae4540aa59b109fa0a52c0aaa56f88a7ae4540
  bbox:
  - -72.171696
  - 43.3643944
  - -72.1715111
  - 43.3645361
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000164 — Nettleton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
Late-Federal/Greek Revival two-storey brick core 26x40ft on stone/brick foundation, clapboarded brick-nogged gable ends, straight pitched roof wide protruding cornice returning at gables, two end chimneys below ridge, 2/2 sash lowered first-storey sills, rear ell. Photo: brick long facade 4-5 bays, small columned entry porch right-of-center, tall end chimneys, gable end left with 2 windows/floor.

## Match decision
assumptive identity_held: nearest 17.9m score22.1, footprint named 'Newport Historical Society Museum' (Nettleton House museum use) 115.7m2 12.9x9.2m vs nomination 12.2x7.9m converge; Opera House rejected by name. Chosen GERS `3cd59209-6fa5-4055-9ad8-070e5393731b` v2, score 22.1, dist 17.9 m, area 115.7 m2, sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.171603525, 43.364465275), never the NRHP point (-72.17155173099997, 43.36423772100005).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at 53.1 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 6.4 m / total 9.2 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 77000164 Nettleton House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Differentiate clapboarded gable ends from brick long walls and verify identity beyond the museum-name convergence.
footprintProblem: unsure-match

12.2x8.0 m brick core matches 26x40 ft nomination; gable roof with returning cornice band, two end chimneys and rear ell are correct.
Long facade bay rhythm and right-of-center columned porch match photo; gable-end two windows per floor present.
Gable ends should read clapboard (brick-nogged), not brick; lowered first-storey sills only approximated.
Footprint named for the historical-society museum use plus size convergence is persuasive but still assumptive.
