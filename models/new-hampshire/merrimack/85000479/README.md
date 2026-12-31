---
nrhp_ref: 85000479
name: Old Webster Meeting House
state: new-hampshire
county: merrimack
city: Webster
address: Off NH 127 on Battle St.
gers_id: 903afbcf-88ee-4ca7-8fe0-5ac699fa7b47
overture_version: 2
status: finished
held_reason: null
lon: -71.7170562
lat: 43.3302497
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000479
sculpt: sculpt.py
anchor:
  lon: -71.7170562
  lat: 43.3302497
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000061d74004e6ed51c047d0f30247aa45401a4520a8e4ed51c0a26f1cc242aa45400f5b1f7be2ed51c04233993b44aa454056ed3fd7e3ed51c052d4997b48aa454061d74004e6ed51c047d0f30247aa4540
  bbox:
  - -71.7171641
  - 43.3301623
  - -71.7169483
  - 43.330337
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000479 — Old Webster Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Two-story rectangular clapboard meeting house, wood-shingle gable roof, granite-slab foundation; west facade 7 bays, 16/12 sash, center Greek Revival double door with 5-light transom; gable-end sides with end doors and single 12/12 attic window in each gable; east rear 5 bays with elevated center window. Photos viewed: south gable, rear long elevation, north side.

## Match decision

Chosen 903afbcf score32.5 dist32.5m area186.5m2 name-sim 1.00 'Old Webster Meeting House' - exact-name convergence with large margin over 1bebed9c (11.1, unnamed 175.4m2); NRHP point offset 32.5m noted, identity confident by name/form 15.8x11.8m.
Anchor = footprint ring vertex-mean (-71.7170562, 43.3302497), never the NRHP point (-71.71706089899999, 43.329868790000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8x11.8 m frame (u at 115.1 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 7.6 m / total 10.6 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85000479 Old Webster Meeting House
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/3/3/4/4 = 3.60
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Gable-end elevations use a centred door with four windows per floor; Section 7/photo show five-bay sides — five upper windows with the end door in an end bay.
footprintProblem: none

Exact-name match and 15.8x11.8m rectangle are convincing despite the 32.5m NRHP point offset; two-storey clapboard block, steep wood-shingle gable and granite-slab base match.
West seven-bay facade with centre Greek Revival double door and transom, and five-bay rear with elevated centre window, are correctly modelled.
Side/gable-end rhythm is the main error (see above), though single attic windows in each gable are present.
No chimneys, correctly; white clapboard and dark shingle roof palette match the photos.
