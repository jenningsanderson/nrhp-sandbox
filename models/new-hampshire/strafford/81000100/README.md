---
nrhp_ref: 81000100
name: Strafford County Farm
state: new-hampshire
county: strafford
city: Dover
address: County Farm Rd.
gers_id: 192b7984-b39d-4b17-b66d-5d65ea0a6328
overture_version: 1
status: finished
lon: -70.9413566
lat: 43.2176601
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000100
sculpt: sculpt.py
anchor:
  lon: -70.9413566
  lat: 43.2176601
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000004b5068fe3dbc51c0ed9e3c2cd49b4540ed4acb483dbc51c06ac020e9d39b4540a5e320d73cbc51c0fdbb3e73d69b4540a6fdc5223cbc51c0d8778f7dda9b4540ca1b60e63bbc51c048895ddbdb9b4540292499d53bbc51c08fd9fe3adc9b454082b4b5743bbc51c08fabec16dc9b4540b885f8d13abc51c011dabcbbdf9b4540b11875ad3dbc51c0da92b0cae09b4540abe573933dbc51c08147af61e19b4540f2ed5d833ebc51c033d879c0e19b45400f327f3b3fbc51c0b6b69503e29b4540e522635a40bc51c0a403ed69e29b45406ed85b6f40bc51c0aa7ea5f3e19b454043f1193f43bc51c08c7967fee29b454001ffefe343bc51c0a60f5d50df9b4540431f2c6343bc51c082678c20df9b4540bf7ff3e244bc51c045b0bb8ad69b4540cc7b9c6942bc51c07b25da9fd59b4540147651f440bc51c0473b6ef8dd9b4540df7998ac40bc51c04d124bcadd9b4540f2d654713ebc51c00c3d62f4dc9b45406e090acd3fbc51c01c0934d8d49b454087f24fba3ebc51c02ebcdc71d49b45404b5068fe3dbc51c0ed9e3c2cd49b4540
  bbox:
  - -70.9417045
  - 43.2174045
  - -70.9410901
  - 43.2178648
publishable: true
held_reason: null
footprint_problem: complex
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
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000100 — Strafford County Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Alms House: large 3-story brick, full basement+attic, U plan, main block approx 140x40 ft, wings 102x38 ft, gabled roof large center gable front, two double-window hipped dormers main, four single gabled dormers each wing, main 19x5 bays, 6/6 sash granite footings, center entrance hipped portico; 1964 one-story kitchen/dining infill between wings, 1970 nursing home in front (not modelled), House of Correction/boiler/laundry/barns are separate contributing buildings not modelled. Photo viewed: distant brick U complex on hill, gabled wings, chimneys, dormers.

## Match decision

Top candidate 192b7984 score 90 point-in-footprint area 1332.2 m2, 44.4x42.9 m U/complex outline matching Alms House main+wings+infill; confident for Alms House. Rejected 1eaf62dc correctional facility 8245 m2 and overlapping 4f9ffd96 wing duplicate.
Anchor = footprint ring vertex-mean (-70.9413566, 43.2176601), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 75.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 11.0 m / total 14.6 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 81000100 Strafford County Farm
Judge agent: separate judge
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Main front has 13 bays vs documented 19 and large centre gable is missing; add bays/gable and fourth dormer per wing.
footprintProblem: complex
U-plan brick Alms House with wings and one-storey infill fits footprint and photo.
Three-storey regular sash, hipped portico, dormers and chimneys read as institutional complex.
Other contributing farm buildings are omitted, as flagged; modelled building is the Alms House.
Openings are compressed, but identity/massing are confident.
