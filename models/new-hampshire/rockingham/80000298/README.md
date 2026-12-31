---
nrhp_ref: 80000298
name: Dame School
state: new-hampshire
county: rockingham
city: Nottingham
address: NH 152
gers_id: 4abf1c03-ff3d-48e7-a3d9-9d87bb030ac8
overture_version: 4
status: finished
held_reason: null
lon: -71.1024539
lat: 43.1208296
eave_height_m: 4.2
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000298
sculpt: sculpt.py
anchor:
  lon: -71.1024539
  lat: 43.1208296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca7619598dc651c04bb3d4d5788f45409f1caace8fc651c093a751ed788f4540b67581dc8fc651c0a6f0a0d9758f4540e1cff0668dc651c05ffc23c2758f4540ca7619598dc651c04bb3d4d5788f4540
  bbox:
  - -71.1025306
  - 43.1207812
  - -71.1023772
  - 43.1208779
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000298 — Dame School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story clapboard Greek Revival former meeting house/school 28ft6in x 40ft9in, gable roof and steeple, single entrance with transom flanked by two windows centered in narrow end, raking cornices with small eave returns, seven 6/6 windows each side (three per side blocked in 1980), miniature-pediment window casings, echinus-profile cornices, three-stage steeple: box lower stage, flush-boarded belfry with segmental-arched louvered openings and moulded cornice, short spire from shallow hipped belfry roof with quill-pen weathervane, concrete foundation, concrete-block chimney NE corner, modern wing SE to school.

## Match decision

Chosen 4abf1c03 score90 point-in-footprint area125.5m2; 12.5m length = 40ft9in documented, width inflated by modern SE wing so main block modelled at documented 8.7m width inside footprint. Rejected cc09eae7 (36.2m, similar-size neighbour east).
Anchor = footprint ring vertex-mean (-71.1024539, 43.1208296), never the NRHP point
(-71.10240091099996, 43.120786192000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 0°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 4.2 m / total 12.5 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000298 Dame School
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Seven side windows per side are all shown open although three per side were blocked in 1980, and an undocumented gable window is added; block/remove accordingly
footprintProblem: merged
Section 7/photos: 1.5-story clapboard Greek Revival building 28ft6in x 40ft9in, gable roof and steeple, single entrance with transom flanked by two windows in narrow end, seven 6/6 windows per side, echinus cornices, three-stage steeple with segmental-arched louvered belfry, short spire from shallow hipped belfry roof, quill-pen weathervane, concrete foundation and NE concrete-block chimney.
Model matches documented dimensions, front door/window rhythm, side bay count, cornice/foundation bands, steeple stages, chimney and quill vane.
Miniature-pediment window casings and transom are not distinctly modelled.
Point-in-footprint match with 12.5m length matching 40ft9in is confident; footprint width is inflated by the modern SE wing, correctly omitted from the historic block, hence merged flag with good fit.
