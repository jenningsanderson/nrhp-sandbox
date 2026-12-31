---
nrhp_ref: 80000421
name: Religious Society of Friends Meetinghouse
state: new-hampshire
county: strafford
city: Dover
address: 141 Central Ave.
gers_id: 95ca280a-699a-4944-9091-6302cd464603
overture_version: 4
status: finished
lon: -70.8729484
lat: 43.1866249
eave_height_m: 6.4
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000421
sculpt: sculpt.py
anchor:
  lon: -70.8729484
  lat: 43.1866249
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c546b06ddb751c09c4eb2d5e59745405211024ddfb751c08a9b093ce6974540f997eebfdfb751c0818f66d1e0974540e87aec78ddb751c093420f6be09745400c546b06ddb751c09c4eb2d5e5974540
  bbox:
  - -70.8730316
  - 43.1865362
  - -70.8728653
  - 43.1867137
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000421 — Religious Society of Friends Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1768 two-story 5-bay gable-roofed clapboard post-and-beam meetinghouse, main block 50x37 ft, molded cornice continued across gable ends, 12/12 and 12/8 sash with three-part caps and bracketed sills, small non-original chimney center ridge, one-story vestibule (early 19th c.) flush-boarded gable, 3 pilasters, broad triangular pediment, separate men's/women's six-panel doors, narrow 6/1 side windows, cement steps. Footprint long axis is N-S with Central Ave west, so vestibule modelled on west long facade (nomination 'south' facade). Photo viewed: tall clapboard long side, 12-pane sash, stone foundation.

## Match decision

Top candidate 95ca280a dist 9.5 m area 207.3 m2 plan 18.4x11.3 m vs main block 15.2x11.3 m (extra length = vestibule/footprint merge); nearest <=25 m, assumptive identity_held, west of Central Ave as described, 130 Central candidate rejected (office suites, 87 m).
Anchor = footprint ring vertex-mean (-70.8729484, 43.1866249), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 83.1°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 6.4 m / total 9.7 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000421 Religious Society of Friends Meetinghouse
Judge agent: separate judge
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Vestibule extends beyond merged footprint and east elevation has 6 bays vs 5-bay main block; reconcile plan length/bays.
footprintProblem: merged
Two-storey clapboard gable meetinghouse, molded cornice, centre chimney and flush-board vestibule match evidence.
Separate men's/women's doors, narrow vestibule side windows and regular sash are convincing.
Stone foundation and cement steps are indicated.
Footprint length includes vestibule/merge, so rooted dimensions are approximate rather than exact.
