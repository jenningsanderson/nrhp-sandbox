---
nrhp_ref: '77000453'
name: Sullivan-Kinney House
state: idaho
county: bannock
city: Pocatello
address: 441 S. Garfield
gers_id: 49af56f4-d04d-449a-ac01-cababf7da42d
overture_version: 2
status: finished
held_reason: null
lon: -112.449556
lat: 42.8577925
eave_height_m: 4.1
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000453
sculpt: sculpt.py
anchor:
  lon: -112.449556
  lat: 42.8577925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e8120ebdc51c5cc09fca694fc96d454019e59997c31c5cc0ebff1ce6cb6d454054c90050c51c5cc06c76a4face6d454023f77475c71c5cc02041f163cc6d4540e8120ebdc51c5cc09fca694fc96d4540
  bbox:
  - -112.449674
  - 42.857706
  - -112.449438
  - 42.857879
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000453 — Sullivan-Kinney House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Stone house dominated by fish-scale shingle mansard roof, tower-like entrance block at 45 degrees in left facade corner, double doors transom flanked pilasters, square one-story bay window right side balancing tower, dormers two street facade + three each other side, iron cresting. Photo: steep mansard entry tower, dormers, stone bay.

## Match decision

Chosen 49af56f4 v2 score90 point-in-footprint area186m2. Rejected 9250cc61 neighbor 11m.
Anchor = footprint ring vertex-mean (-112.449556000, 42.857792500), never the NRHP point
(-112.44954816899997, 42.85787577100007). Overture 2026-12-16.0, GERS 49af56f4-d04d-449a-ac01-cababf7da42d v2,
score 90.0, dist 0.0m, area 185.9m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 13.5x13.8 m frame u at 129.5° (see sculpt.py), roof/tower massing per nomination. Front -v; entry tower -u/-v corner rotated block approximated axis-aligned + steep pyramid mansard cap; main mansard as steep hip.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.1 m / total 9.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.6, 0.54, 0.46, 1], roof [0.38, 0.34, 0.32, 1], accent [0.86, 0.81, 0.71, 1], texture ashlar.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 77000453

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/4/5 = 3.60
Verdict: PASS
Largest discrepancy: Entry tower is a short pyramid cap, not the tall fish-scale mansard tower in photo; cresting rail floats offset.
footprintProblem: none — point-in-footprint, area 186m2

Mansard mass, two street dormers, stone bay and double-door entry present.
