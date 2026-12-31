---
nrhp_ref: 83004076
name: Stone Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Old Marlborough Rd.
gers_id: 2d8582e5-d078-4af2-a51b-a0f5958b76fe
overture_version: 5
status: finished
held_reason: null
lon: -72.1473211
lat: 42.8947754
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004076
sculpt: sculpt.py
anchor:
  lon: -72.1473211
  lat: 42.8947754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000081ddfafa6b0952c0c683d2bc88724540b044566d6d0952c02a15f99a8a72454014048f6f6f0952c0bb7f2c4487724540b0fc9efd6d0952c057ee05668572454081ddfafa6b0952c0c683d2bc88724540
  bbox:
  - -72.1474265
  - 42.894696
  - -72.1472156
  - 42.8948549
publishable: true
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004076 — Stone Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

Stone Farm/Blueberry Hill Farm: clapboard main house 2-1/2 stories, 5-bay facade, pair of semi-octagonal 2/2 oriel windows first floor, peaked central dormer (cross-gable), corner boards, 6/6 windows; long 1-1/2-story wing with four gabled dormers on wing facade. T-plan barn east and 1930 Cape cottage further east not modelled. Photos: house+wing in snow, and barn separately.

## Match decision

ASSUMPTIVE identity_held: nearest 2d8582e5 142.2m2 dist30.1m score9.9, next 101m/149m rejected by distance (south complex across Old Marlborough Rd); diagonal rectangle read as main+wing compressed in ML outline, wing dormers/oriels modelled inside it, barn/cottage east excluded. 25-50m band: isolation + roadside farm-complex convergence.
Chosen GERS `2d8582e5-d078-4af2-a51b-a0f5958b76fe` v5, score 9.9, dist 30.1 m,
area 142.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.1473211, 42.8947754), never the NRHP point
(-72.14779986399998, 42.894758954000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 48.1°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 6.0 m / total 8.6 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004076 Stone Farm
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Main-plus-wing plan is compressed into the small diagonal footprint; verify identity/scale before treating proportions as settled.
footprintProblem: unsure-match
2.5-story main block, long 1.5-story wing, four wing dormers, peaked central dormer and paired first-floor oriels are all legible against the snow photo.
Oriels are boxy rather than semi-octagonal and shutters/corner-board emphasis is weak, but bay rhythm remains regular and convincing.
Identity is assumptive at 30.1 m, score 9.9, with barn/cottage excluded; form convergence is strong enough for footprint 3, not higher.
White clapboard/dark roof palette and both chimneys match; no silhouette invention beyond documented dormers.
