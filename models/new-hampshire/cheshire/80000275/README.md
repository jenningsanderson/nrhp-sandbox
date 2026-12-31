---
nrhp_ref: 80000275
name: Dublin Town Hall
state: new-hampshire
county: cheshire
city: Dublin
address: NH 101
gers_id: 826e9ea8-e3f2-4555-82c2-9414f1c23eb6
overture_version: 2
status: finished
lon: -72.060835767
lat: 42.905732325
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000275
sculpt: sculpt.py
anchor:
  lon: -72.060835767
  lat: 42.905732325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000858549a7e40352c0f05586ccf07345403dea549ee50352c014a232b4f0734540490b3c9ce50352c0c67ab482f07345403dea549ee50352c014eae923f07345409c09979fe50352c00e89d6e5ef7345403d8e3056e50352c03501d072ea73454020306a52e50352c0f9e81e23ea734540f1e2b32be30352c09a0ef857ea7345400f9d9e77e30352c04987e2e9f0734540c70446a8e30352c0cc09dae4f073454002791b40e40352c0ea5097d6f0734540f69c4f78e40352c0d813b8d0f0734540858549a7e40352c0f05586ccf0734540
  bbox:
  - -72.0608901
  - 42.9055828
  - -72.0607404
  - 42.9057896
publishable: true
held_reason: null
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000275 — Dublin Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1883 Shingle Style remodelled 1916 Colonial Revival, 2.5-story frame 39x58ft white clapboard; monumental Palladian window second story gable front projecting above entrance on four Doric columns with entablature; semi-octagonal second-story bays with conical roofs both sides; original tower/spire removed in remodel (not modelled). Photo p1 viewed: steep front gable, Palladian window, columned porch, double door with transom, small square windows flanking.

## Match decision

CONFIDENT: top candidate score 59.3 dist 5.7m, OSM name 'Dublin Town Hall' name-sim 1.00, 237.3m2, 12.1m wide matches 39ft; length incl portico/rear. Rejected Dublin Town Archives candidate SW. Chosen GERS `826e9ea8-e3f2-4555-82c2-9414f1c23eb6` v2, score 59.3,
dist 5.7 m, area 237.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.060835767, 42.905732325), never the NRHP point
(-72.06094623499996, 42.90561743000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof and documented wings/extensions
   (u axis 0.4°; see sculpt.py `massing()`).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (`openings()`).
3. Refinement: bands/cornices, chimneys, porch/tower/bays, steps as documented
   (`refinement()`); lettering not modelled.
5. Stage-5 fix (judge 3/3/3/4/4, HELD): projecting gable-front Palladian bay built above portico (walls to 8.6m, own pediment gable to 10.25m) with Palladian arch + side lights moved onto its front (front no longer flat); semi-octagonal side bays given grouped centre+angled windows, accent slab removed.

Heights eave 7.4 m / total 11.6 m from nomination
form/dimensions and photo proportion. Unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000275 Dublin Town Hall
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Model the projecting gable-front Palladian bay above the portico; front is currently flat.
footprintProblem: none
39x58 ft white clapboard 2.5-storey gable block, four Doric columns with entablature, double door, small square flanking windows and semi-octagonal side bays with conical roofs are present; removed tower correctly omitted.
Monumental Palladian window is reduced to a flat arch plus side windows on a non-projecting front, losing the 1916 remodel's defining feature.
Side bays are full cylinders with weak window grouping; side/rear rhythm is invented.
Named footprint fit is exact and palette right, but front-feature simplification drops it below the bar.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Palladian bay projects 1.5 m with its own pediment gable, more than the text's 'projects slightly' within the main gable front.
footprintProblem: none
Projecting bay puts the monumental Palladian arch/side lights above the portico and semi-octagonal side bays now have grouped centre+angled windows; rhythm regular, no window regression.
Improvement from prior 3.40 to PASS, with bay over-projection the remaining silhouette fault.
