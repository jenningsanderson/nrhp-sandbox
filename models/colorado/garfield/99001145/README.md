---
nrhp_ref: 99001145
name: Missouri Heights School
state: colorado
county: garfield
city: Carbondale
address: Cty Rd. 102, 0.5 mi. E of jct. with Cty Rd. 100
gers_id: 9db6c77b-1e9b-4cfa-b19d-bf58e8adb087
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.137757
lat: 39.432244499999996
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001145
sculpt: sculpt.py
anchor:
  lon: -107.137757
  lat: 39.432244499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002448a5d8d1c85ac01b62bce655b743402448a5d8d1c85ac01efe9aac51b74340a19dd32cd0c85ac01efe9aac51b74340a19dd32cd0c85ac01b62bce655b743402448a5d8d1c85ac01b62bce655b74340
  bbox:
  - -107.137808
  - 39.43218
  - -107.137706
  - 39.432309
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001145 — Missouri Heights School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; one-room schoolhouse. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The open grounds have been cleared of sagebrush and are planted with native grass, with old concrete walkways connecting the school building with the teacherage, the outhouses, a water cistern and the coal shed. DESCRIPTION OF THE SCHOOL BUILDING________ The one-story, rectangular school building is located in the northeast corner of the site. Rising from a concrete foundation that is covered above grade by a separate poured concrete water table, the exterior walls of the wood frame building are finished with white drop siding with green corner boards. Impressed into the concrete water table on the west side of the schoolhouse is the date "Nov. 1, 1917." In addition to the perimeter foundation, the building is supported by three massive log beams brought from nearby Basalt Mountain and installed in 1917 to provide floor strength for community dances. The north and south gable end walls are finished with square butt wood shingles, and the gabled roof is covered with asphalt shingles (installed over much older wood shingles), a tin ridge cap and shallow boxed eaves.

## Match decision

Chosen GERS `9db6c77b-1e9b-4cfa-b19d-bf58e8adb087` v2, score 35.9, dist 4.1 m,
area 126 m², sources OpenStreetMap, Microsoft ML Buildings. score 35.9 dist 4.1m area 126m2 margin 35.9.
Anchor = footprint ring vertex-mean (-107.137757, 39.432244499999996), never the NRHP point [-107.13785608999996, 39.43226536800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×8.8 m block on footprint axes
   (u at 90.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; one-room schoolhouse.

Heights eave 3.6 m / total 6.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.8, 0.76, 0.68, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 99001145 Missouri Heights School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/3/2.5/3.5/4 = 3.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: white drop-siding school massing present but porch/chimney additions and irregular openings not documented
footprintProblem: none
