---
nrhp_ref: '95000038'
name: Threatt Filling Station
state: oklahoma
county: oklahoma
city: Luther
address: Jct. of US 66 and Pottawatomi Rd., SW corner
gers_id: e6acdb42-8d19-46b0-b8a4-05dd45e701af
overture_version: 1
status: finished
held_reason: null
lon: -97.14147909
lat: 35.66635407
eave_height_m: 4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000038
sculpt: sculpt.py
anchor:
  lon: -97.14147909
  lat: 35.66635407
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e702f2800d4958c0e481c8224dd54140044477ff0e4958c01a0b54104dd541404c21eb040f4958c03473373e49d541409449b2b30d4958c099805f2349d54140db2626b90d4958c0f29716f549d54140e702f2800d4958c0f29716f549d54140e702f2800d4958c0e481c8224dd54140
  bbox:
  - -97.1415417
  - 35.6662945
  - -97.1414492
  - 35.6664165
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 95000038 — Threatt Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story square native-stone house-type filling station c.1915, beaded mortar, concrete foundation, moderately pitched cross-gabled roof, clapboard gable ends, wide eaves/knee braces, central rear brick chimney, front gable over recessed double doors flanked display windows, diamond side windows, pumps in front.

## Match decision

Chosen GERS `e6acdb42-8d19-46b0-b8a4-05dd45e701af` v1, score 115.0, dist 0.0 m,
area 106.6 m², candidate name 'Threatt Filling Station', sources ['OpenStreetMap'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.14147909, 35.66635407), never the NRHP point
(-97.14146078099998, 35.66636542200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.4×13.5 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 3 front bays, 3 side bays, 1 floor(s), rect openings, centred entry.
3. Refinement: documented features (crossgable,chimney,signpost); sign lettering not modelled.

Heights eave 4 m / total 7.2 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 95000038 Threatt Filling Station
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story square native-stone house-type filling station c.1915, beaded mortar, concrete foundation, moderately pitched cross-gabled roof, clapboard gable ends, wide eaves/knee braces, central rear brick chimney, front gable over recessed double doors flanked display windows, diamond side windows, pumps in front. Model: 1. Massing: footprint-rooted 8.4×13.5 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 3 front bays, 3 side bays, 1 floor(s), rect openings, centred entry. 3. Refinement: documented features (crossgable,chimney,signpost); sign lettering not modelled. Match: score 115.0, dist 0.0 m, area 106.6 m², candidate name 'Threatt Filling Station', sources ['OpenStreetMap']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.14147909, 35.66635407), never the NRHP point (-97.14146078099998, 35.66636542200007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
