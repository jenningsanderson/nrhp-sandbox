---
nrhp_ref: 84002812
name: Hills Memorial Library
state: new-hampshire
county: hillsborough
city: Hudson
address: 16 Library St.
gers_id: a92cfcc4-46c8-4730-ae7b-d76c0d5cf474
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.438195673
lat: 42.765172767
eave_height_m: 8.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002812
sculpt: sculpt.py
anchor:
  lon: -71.438195673
  lat: 42.765172767
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000f93fd1860ddc51c06125d52df1614540f33746570edc51c0a3a4d12ef061454070e6fcb90ddc51c032ef2719ef614540c4e7f3f60cdc51c0d41a39c1ed614540dc15551a0cdc51c074547fceee6145409b2963320bdc51c0bc202235ed61454055c8f03309dc51c0b52968a4ef614540dd94f25a09dc51c0628731e9ef6145404f67ddf508dc51c0d8898164f06145404facf82b09dc51c08b1a4cc3f06145407f92f1de07dc51c0840f255af2614540a131ee610adc51c022991fc9f6614540e2a716b60bdc51c0c4680c29f5614540e81f33060cdc51c07022fab5f561454070cc576e0edc51c0efd984c5f2614540f93fd1860ddc51c06125d52df1614540
  bbox:
  - -71.4383808
  - 42.7650515
  - -71.4379804
  - 42.7653438
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 84002812 — Hills Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1.5-story cross-plan uncoursed fieldstone library, Spanish clay tile gable roof, first floor 7ft above grade/high basement, flat/pointed arch windows with fieldstone voussoirs; transverse block slightly higher with west entrance porch (fieldstone piers, diagonal buttresses, cypress half-timbered gallery above with three 12-light casements, incised vergeboards) and east semicircular rear projection with conical roof, large fieldstone chimney, wide casement windows; main block large multi-light casements each side/end, projecting bargeboards/wooden pinnacles at gable peaks. Photo 1 (front SW) viewed.

## Match decision

Chosen a92cfcc4 v3 score90 dist0 area595.5 point-in-footprint, cross/merged outline incl. east rectangular block. REJECTED 9d82472e named Hills Memorial Library score53 dist37m: name-sim only, point not in it; historic building at 16 Library St is the point-in-footprint stone building now superintendent office. identity confident, east block/addition footprint fit flagged in model.
Identity: confident: point-in-footprint score90 dist0; footprint now named 'Office of the Superintendent' (historic library repurposed); named 'Hills Memorial Library' candidate 37m NE rejected as later library building/name transfer.
Anchor = primary footprint ring vertex-mean (-71.438195673, 42.765172767), never the NRHP point [-71.43820571099997, 42.765191163000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 40.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

5. Stage-5 fix (judge 3.00, largest: east later block overwhelms): east block reduced (5.0 m eave/6.8 ridge), narrowed and separated by recessed flat connector so cross-plan stone library, west porch gallery and conical rear bay dominate; regular east-block windows; fieldstone chimney moved to conical bay.

Heights eave 8.0 m / total 11.6 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84002812 Hills Memorial Library
Judge agent: separate judge
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Reduce/separate east rectangular later block so cross-plan stone library, west porch gallery and conical rear bay dominate.
footprintProblem: merged
Cross-plan, transverse higher block, semicircular conical rear projection present, but east block in 595m2 footprint overwhelms historic form.
Large arched casements and gallery three-light windows coded; porch entrance raised correctly.
Fieldstone piers/buttresses, timber studs, pinnacles, large chimney and steps present.
Fieldstone/Spanish tile palette correct. Point-in-footprint identity confident vs named later library, but footprint merged/too-big.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Fieldstone chimney now pokes through the conical bay roof edge; shift it clear of the cone and keep the east block subordinate.
footprintProblem: merged
Improvement vs prior 3.00: east later block reduced/narrowed behind a recessed connector, so the cross-plan stone library, west porch gallery and conical rear bay dominate; regular east-block windows added.
Regression check vs stage 3: arched casement regularity and pinnacles preserved, but the relocated chimney intersecting the cone is a new silhouette flaw.
595 m2 merged footprint is better handled (fit 2->3) yet mean stays below the pass bar, HELD.
