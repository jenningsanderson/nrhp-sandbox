---
nrhp_ref: 80000284
name: Dorchester Community Church
state: new-hampshire
county: grafton
city: Dorchester
address: Off NH 118
gers_id: 4f827e81-1e0b-46ec-b7b7-c28b92dd28f8
overture_version: 1
status: finished
held_reason: null
lon: -71.9497873
lat: 43.7572091
eave_height_m: 4.3
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000284
sculpt: sculpt.py
anchor:
  lon: -71.9497873
  lat: 43.7572091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dab16c41cafc51c0e7d95141eae04540dbd14900c8fc51c09a982ec4eae045402222eb5fc8fc51c0e5e14e33eee0454021020ea1cafc51c0332372b0ede04540dab16c41cafc51c0e7d95141eae04540
  bbox:
  - -71.9498675
  - 43.7571489
  - -71.9497071
  - 43.7572693
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000284 — Dorchester Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1828 South Meeting House moved/rebuilt smaller 1883: simple white clapboard rectangle, steeply pitched roof, entrance in south wall flanked by windows, round window in pediment, one row side windows, plain cornices/pilasters/corner posts, square tower with open belfry+dome+weathervane set well back over roof. Photo confirms: 3 shuttered side windows, shuttered front pair, round pediment window, cupola dome.

## Match decision

Chosen top candidate exact name, point-in-footprint, score 115. Rejected a04af796 Dorchester Town House east.
Chosen GERS `4f827e81-1e0b-46ec-b7b7-c28b92dd28f8` v1, score 115.0, dist 0.0 m,
area 131.5 m², name Dorchester Community Church, sources OpenStreetMap.
Identity: confident (point-in-footprint, name exact, score 115).
Anchor = footprint ring vertex-mean (-71.9497873, 43.7572091), never the NRHP point
(-71.94980186499998, 43.75717005300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 9°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.3 m / total 12.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000284 Dorchester Community Church
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/5 = 4.2
Verdict: PASS
Largest discrepancy: Minor: shutters/corner pilasters are thin; no major discrepancy.
footprintProblem: none
Steep gable white church, set-back square tower, open belfry, dome and weathervane match photo.
South entrance flanked by shuttered windows, round pediment window and three side windows are correct.
Plain cornices/corner boards and small rear chimney are appropriately restrained.
Exact-name point-in-footprint match; footprint fit excellent.
