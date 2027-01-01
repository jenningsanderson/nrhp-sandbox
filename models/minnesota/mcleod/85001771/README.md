---
nrhp_ref: '85001771'
name: Goodnow, Merton S., House
state: minnesota
county: mcleod
city: Hutchinson
address: 446 S. Main St.
gers_id: be0b02f3-3a1d-4d27-9246-9a6d15dfec11
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest, merged house+garage'
lon: -94.36962202
lat: 44.88679899
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001771
sculpt: sculpt.py
anchor:
  lon: -94.36962202
  lat: 44.88679899
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c6dd205aab9757c0875e358584714640799f9916ab9757c0a0ac736781714640a9296e81a99757c0d08c34a781714640c154336ba99757c0120c31a8807146403faa61bfa79757c041ecf1e7807146403faa61bfa79757c0d08c34a78171464022dc099ba69757c0e7fc14c78171464022dc099ba69757c0769d5786827146409f1793a3a59757c08e0d38a6827146403a2174d0a59757c06fee5465847146406fa76384a69757c0c2be9d448471464022dc099ba69757c0fd8e972485714640c6dd205aab9757c0875e358584714640
  bbox:
  - -94.3698335
  - 44.8867388
  - -94.3694848
  - 44.8868757
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest, merged house+garage'
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001771 — Goodnow, Merton S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1913 Purcell & Elmslie Prairie house, 1.5 story, dark brown brick first floor, pale yellow stucco upper, medium cross-gabled roof wide overhanging eaves projecting beams, 1-story glazed sun porch front, south entry wing Richardsonian arch leaded 'G' door, two dormers south roof, brick belt course linking first-floor windows, grouped windows, rear concrete-block garage + detached garage. Photo looking northwest viewed.

## Match decision

Chosen GERS `be0b02f3-3a1d-4d27-9246-9a6d15dfec11` v4, score 31.2, dist 8.8 m,
area 293.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest be0b02f3 score31.2 dist8.8m area293.3m2 bbox27.5x15.1m assumptive <=25m identity_held; footprint merged house+garage west, model house east + lower garage.
Anchor = footprint ring vertex-mean (-94.36962202, 44.88679899), never the NRHP point [-94.36959302199995, 44.88666885500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.9×16.3 m extent on footprint axes (u at -5.0°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 5.4 m / total 8.6 m from nomination form and photo
proportion. Wall [0.42, 0.3, 0.22, 1], roof [0.3, 0.26, 0.22, 1], accent [0.85, 0.78, 0.55, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 85001771

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: cross-gabled Prairie roof and merged house-plus-garage extent are coarse; glazed sun porch and south entry arch read weakly
footprintProblem: none

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

1.5-storey cross-gabled massing, wide eaves/projecting beams, pale stucco upper over dark brick, dormers, belt course and lower garage capture the Purcell & Elmslie house. Grouped/leaded windows, Richardsonian entry arch with 'G' door, and sun-porch glazing are under-modelled. Regression/detail: windows mostly regular/grouped, chimney and dormers present, no silhouette confusion; do not add ornament without photo evidence.
