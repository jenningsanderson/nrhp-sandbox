---
nrhp_ref: '92001413'
name: McLaren, William and Elizabeth, House
state: idaho
county: nez-perce
city: Lewiston
address: 1602 15th Ave.
gers_id: 0f6386d5-a9c5-40e6-9563-42c570ceb20e
overture_version: 4
status: finished
held_reason: null
lon: -117.00912961
lat: 46.40480828
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001413
sculpt: sculpt.py
anchor:
  lon: -117.00912961
  lat: 46.40480828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006695e35f95405dc0f34707dad333474012047e4397405dc08e0ccdd0d3334740c40a123697405dc0a8d60cbace3347408f11f52796405dc0255415bfce3347409b32dc2596405dc09db8c1f5cd334740d80baab294405dc043b577fccd3347401fe91db894405dc072bd12edcf3347407990436994405dc09c3cc0eecf334740136c127294405dc058cbf852d33347403d16365e95405dc0700dc74ed33347406695e35f95405dc0f34707dad3334740
  bbox:
  - -117.0092324
  - 46.4047229
  - -117.0090583
  - 46.4049027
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

# 92001413 — McLaren, William and Elizabeth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Two-story main cube on high basement, cross-gable, two one-story hipped ells south, coursed ashlar stone foundation, wood clapboards, asphalt roof, Palladian window center broad north gable second story, wrap-around porch NW corner on six Tuscan columns, turned balusters, triangular pediment over door, bay windows first story, 1/1 sash, small lights upper windows. Photo: north/west corner, porch, cross gables.

## Match decision

Chosen 0f6386d5 v4 score90 point-in-footprint area231m2. Rejected d3070360 (Asposas house east, separate ref) and a16688e9 rear neighbor.
Anchor = footprint ring vertex-mean (-117.009129610, 46.404808280), never the NRHP point
(-117.00912040099996, 46.40480127500007). Overture 2026-12-16.0, GERS 0f6386d5-a9c5-40e6-9563-42c570ceb20e v4,
score 90.0, dist 0.0m, area 230.7m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 13.2x19.8 m frame u at 0.8° (see sculpt.py), roof/tower massing per nomination. Front north +v; main block north portion, hipped ells demoted south within footprint.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.6 m / total 9.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.84, 0.8, 0.7, 1], roof [0.38, 0.33, 0.3, 1], accent [0.92, 0.9, 0.84, 1], texture clapboard.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 92001413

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
Largest discrepancy: Rear hipped ells read as flat-roofed boxes and Palladian window is fragmented.
footprintProblem: none — point-in-footprint, area 231m2

Cross-gable cube, wrap porch on columns, pediment and clapboard palette match north/west photo.
