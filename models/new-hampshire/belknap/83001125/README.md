---
nrhp_ref: 83001125
name: Centre Congregational Church
state: new-hampshire
county: belknap
city: Gilmanton
address: Province Rd.
gers_id: c7d8f96e-0016-4504-a36b-d9001f7b0fe6
overture_version: 2
status: finished
held_reason: null
lon: -71.413947725
lat: 43.4255041375
eave_height_m: 6.0
total_height_m: 15.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001125
sculpt: sculpt.py
anchor:
  lon: -71.413947725
  lat: 43.4255041375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b40f689f7dda51c038c6a9317cb64540e2ccafe680da51c0df9a85877ab64540b37c5d867fda51c059b5b5cf74b645403c1ee9c27eda51c089c3883375b64540e9da72897eda51c0d67a754474b64540babbce867cda51c03bf82e4a75b645409cb92ccb7cda51c0e769656776b64540147afd497cda51c040c9d3a876b64540b40f689f7dda51c038c6a9317cb64540
  bbox:
  - -71.4141175
  - 43.4254232
  - -71.413836
  - 43.4256651
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001125 — Centre Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Late Federal wooden church: 1-story gable main block auditorium, 2-story pedimented entry pavilion south narrower, 2-stage square belfry above pavilion, convex metal tower roof; granite foundation, clapboard/flush-board south front, box cornice/frieze; large semicircular-arch 20/20 windows fanlights, 4 each east/west side, 2 rear + semielliptical gable louver; south double doors columns/entablature, arched window each side, swag panel above; belfry arched louvers pilasters. Photo 1 south/east viewed.

## Match decision

ASSUMPTIVE identity_held: nearest candidate c7d8f96e score30 dist22.9m area381.8m2 named Gilmanton Community Church class church on Province Rd; academy footprint south rejected (that is 83001127).
Anchor = footprint ring vertex-mean (-71.413947725, 43.4255041375), never the NRHP point
(-71.41355178899994, 43.42550893500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 19°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.
5. Fix (stage-5, judge 3.40 HELD): main block/pavilion slimmed inside assumptive footprint (not filling it), convex bell metal tower roof replacing pyramid (total 15.55 m), exterior chimney moved to rear facade, swag panel + pilasters + rear gable louver added. Identity/footprint still assumptive/held. Regression check: 4 arched side windows/side and south rhythm retained.

Heights eave 6.0 m / total 15.55 m (stage-5 convex tower roof/finial). Eave 6.0 main/total 15.55m tower from Photo 1 proportion.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001125 Centre Congregational Church
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Slim main block/pavilion to footprint, convex tower roof, and move exterior chimney to rear facade.
footprintProblem: unsure-match
Gable auditorium, narrower entry pavilion and two-stage belfry follow Section 7, but block is very deep/wide for outline.
Four arched side windows, rear pair and south arched windows/double door are regular and documented.
Columns/entablature present; swag panel absent and belfry cap is pyramid not convex metal roof.
Assumptive nearest named Gilmanton Community Church at 22.9 m; identity held, footprint 3.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Confirm assumptive church identity; main block remains deep/wide inside the outline and convex roof reads weakly.
footprintProblem: unsure-match
Slimmed pavilion/block, convex stacked-frustum tower roof, rear exterior chimney, swag panel, pilasters and rear gable louver improve detail while four arched side windows and south rhythm stay regular. Identity remains assumptive nearest named church at 22.9 m, capping footprint fit at 3. Improvement from prior mean 3.40.
