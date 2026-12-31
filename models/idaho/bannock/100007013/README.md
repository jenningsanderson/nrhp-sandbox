---
nrhp_ref: '100007013'
name: Bethel Baptist Church
state: idaho
county: bannock
city: Pocatello
address: 401 North 5th Ave.
gers_id: 4552a226-13ff-4d83-b4de-8b7887e8976b
overture_version: 3
status: finished
held_reason: null
lon: -112.44651665
lat: 42.86876625
eave_height_m: 6.6
total_height_m: 11.0
materials:
  nomination_text: https://history.idaho.gov/wp-content/uploads/Bethel_Baptist_Church_100007013.pdf
  nomination_photos: https://history.idaho.gov/wp-content/uploads/Bethel_Baptist_Church_100007013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007013
  note: NPS Text/Photos PDFs not digitized (placeholder returned); Idaho SHPO nomination
    PDF used as substitute, photos in same PDF
sculpt: sculpt.py
anchor:
  lon: -112.44651665
  lat: 42.86876625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007ed41522961c5cc0d42afa43336f4540fb294476941c5cc0641f6459306f4540d9bbf550911c5cc09eb5db2e346f45404424f900931c5cc0de3cd521376f45407ed41522961c5cc0d42afa43336f4540
  bbox:
  - -112.4466634
  - 42.868663
  - -112.4463694
  - 42.86887
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 100007013 — Bethel Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

SHPO substitute (NPS Text/Photos not digitized; placeholder PNG returned): 1922 raised basement, 1950 first story; rectangular one-story concrete-block on raised poured-concrete basement, moderately pitched front gable asphalt roof ridge NE-SW, vinyl gable ends/soffits, wood-frame vinyl steeple near front with steep pyramidal roof + fiberglass cross, brick chimney rear NW slope, rounded block corners, red-brick sills, glass-block transom, fixed + 1/1 windows, basement horizontal sliding windows, primary NE elevation double door + large fixed window + octagonal vent, two 9-riser concrete stairs to platform, SE side four 1/1 + small fixed, basement four horizontal. SHPO photos viewed: white church, steeple, corner stairs.

## Match decision

Chosen 4552a226 v3 score90 point-in-footprint area263m2 20.4x13.0m. Rejected e33c7945 large block 31m NW.
Anchor = footprint ring vertex-mean (-112.446516650, 42.868766250), never the NRHP point
(-112.44647928299997, 42.86880477600005). Overture 2026-12-16.0, GERS 4552a226-13ff-4d83-b4de-8b7887e8976b v3,
score 90.0, dist 0.0m, area 263.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 20.4x13.0 m frame u at 39.9° (see sculpt.py), roof/tower massing per nomination. Front NE = +u gable end; ridge along u. Materials link is Idaho SHPO nomination PDF (substitute, noted).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.6 m / total 11.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.9, 0.88, 0.82, 1], roof [0.42, 0.38, 0.34, 1], accent [0.62, 0.3, 0.24, 1], texture concrete.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 100007013

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/4/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Front large fixed window/glass-block transom weak and side/basement window counts are off by one.
footprintProblem: none — point-in-footprint, 20.4x13.0m, area 263m2

Raised-basement front-gable church, steeple with cross, rear chimney, white block walls and corner stairs match SHPO evidence.
