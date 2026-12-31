---
nrhp_ref: 82001684
name: Milford Cotton and Woolen Manufacturing Company
state: new-hampshire
county: hillsborough
city: Milford
address: 2 Bridge St.
gers_id: 57bab3e4-f9b9-4558-8e75-96b3d2e8f166
overture_version: 2
status: finished
lon: -71.64852924285715
lat: 42.83670305
eave_height_m: 10.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001684
sculpt: sculpt.py
anchor:
  lon: -71.64852924285715
  lat: 42.83670305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d25f9e8488e951c000b0952b176b454029965b5a8de951c02592e865146b45404d4464fd8be951c0641e9eca0e6b4540b25f1c0181e951c05c4fbeea126b4540e7e50bb581e951c0c0e0e4c8146b4540fba188fb7ee951c03bf6589f176b4540e3e9f06b7fe951c0bebacf96186b4540ad6301b87ee951c05260014c196b4540879d730179e951c0224cf6741a6b4540211a828879e951c025afce31206b4540a1fa624a7fe951c061fbc9181f6b4540a1fa624a7fe951c0cd5598631e6b45405945c9f580e951c09e616a4b1d6b4540ff9da34481e951c07f2e1a321e6b4540d25f9e8488e951c000b0952b176b4540
  bbox:
  - -71.6492525
  - 42.8363889
  - -71.6480106
  - 42.83692
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001684 — Milford Cotton and Woolen Manufacturing Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mill complex by Souhegan River: 3-story frame cotton mill core, bell cupola mid-ridge, 3 south dormers, large stair/elevator tower south wall, paired sash granite sills/lintels; 1916 3-story brick flat-roof additions both ends, 1883 brick machine shop at right angle east with smokestack enveloped, 1-story south addition to Bridge St. Photo south elevation: long mill, cupola, tall stack east, low south range.

## Match decision

Chosen GERS `57bab3e4-f9b9-4558-8e75-96b3d2e8f166` v2, score 90.0, dist 0.0 m,
area 2402 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0, dist 0.0m point-in-footprint, 2402m2, named Milford Mill.
Identity: confident.
Anchor = footprint ring vertex-mean (-71.64852924285715, 42.83670305), never the NRHP point
(-71.64877209599996, 42.836643636000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 14°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 10.0 m / total 13.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001684 Milford Cotton and Woolen Manufacturing Company
Judge agent: separate judge
Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Differentiate frame cotton-mill core from 1916/1883 brick additions in material/color.
footprintProblem: complex
Long gabled core, flat brick end additions, south range, stair tower, cupola and tall stack match complex/photo.
Regular paired sash bays on core/additions/south range; three south dormers present.
Bell cupola mid-ridge and enveloped smokestack are correct silhouette details.
All-brick texture wrongly covers frame core. 2402m2 point-in footprint is whole complex, hence complex.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.
