---
nrhp_ref: '78001044'
name: St. Joseph's Catholic Church
state: idaho
county: bannock
city: Pocatello
address: 455 N. Hayes
gers_id: 999c8210-98f1-4e00-92ca-2fa0a3ce8f6d
overture_version: 2
status: finished
held_reason: null
lon: -112.4571586
lat: 42.8626991
eave_height_m: 7.6
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001044
sculpt: sculpt.py
anchor:
  lon: -112.4571586
  lat: 42.8626991
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008ba94fcd401d5cc07fb1ad55716e4540e36cdf48451d5cc0e1e533ea6b6e45405b61fa5e431d5cc065187783686e4540049e6ae33e1d5cc003e4f0ee6d6e45408ba94fcd401d5cc07fb1ad55716e4540
  bbox:
  - -112.4573538
  - 42.8625645
  - -112.4569634
  - 42.8628337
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001044 — St. Joseph's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Stone Gothic Revival parish church, clapboarded wood-frame open belfry capped octagonal copper spire ball+cross finial, second-story round windows: gable Star-of-David motif (not modelled as star geometry; round window only), tower two wheel windows, Gothic lancets, stone nave. Photo: front tower left, steep gable nave right, round window over paired lancets, spire cross.

## Match decision

Chosen 999c8210 v2 score103 point-in-footprint named Saint Joseph Chapel area430m2. Rejected 62a0fffe adjacent block 4.8m (parish/school mass).
Anchor = footprint ring vertex-mean (-112.457158600, 42.862699100), never the NRHP point
(-112.45713004199996, 42.862777434000066). Overture 2026-12-16.0, GERS 999c8210-98f1-4e00-92ca-2fa0a3ce8f6d v2,
score 103.0, dist 0.0m, area 430.4m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 29.0x14.9 m frame u at 39.3° (see sculpt.py), roof/tower massing per nomination. Nave ridge along u, front/tower -u end; spire cone (octagonal approx) + cross, not statue.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.6 m / total 24.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.52, 0.46, 1], roof [0.3, 0.34, 0.36, 1], accent [0.88, 0.84, 0.76, 1], texture ashlar.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 78001044

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Round Star-of-David window reduced to plain round window and belfry openings simplified.
footprintProblem: none — named Saint Joseph Chapel, point-in, area 430m2

Stone nave, lancets, clapboard belfry, octagonal spire with ball/cross and front tower match photo.
