---
nrhp_ref: '16000370'
name: Carrier Congregational Church
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 9bdea85a-7f80-47f7-ae8c-8c5773fa8249
overture_version: 4
status: finished
held_reason: null
lon: -98.022908125
lat: 36.47708595
eave_height_m: 7.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000370
sculpt: sculpt.py
anchor:
  lon: -98.022908125
  lat: 36.47708595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ffc23c2758158c0f0da4a54143d424045c5eef1788158c04fe38343143d42408d8b59e5788158c0a0c6bdf90d3d4240dc6223b5758158c040be840a0e3d42405ffc23c2758158c0f0da4a54143d4240
  bbox:
  - -98.0230069
  - 36.476989
  - -98.0228093
  - 36.4771829
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 16000370 — Carrier Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 red-brick Colonial Revival church house, white trim/cornice, flat roof with parapet, octagonal cupola with arched openings and dome, arched windows, pedimented east entry, side wing. Photos viewed (east, north).

## Match decision

Chosen GERS `9bdea85a-7f80-47f7-ae8c-8c5773fa8249` v4, score 90.0, dist 0.0 m,
area 369.5 m², sources Microsoft ML Buildings. score 90 point-in-footprint, 370m2; identity confident.
Anchor = footprint ring vertex-mean (-98.022908125, 36.47708595), never the NRHP point [-98.02290199999999, 36.477077000000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 7.4 m / total 12.6 m from nomination form and photo
proportion. Wall [0.58, 0.26, 0.2, 1], roof [0.45, 0.44, 0.43, 1], accent [0.92, 0.9, 0.86, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 16000370 Carrier Congregational Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: documented dome absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1928 red-brick Colonial Revival church house, white trim/cornice, flat roof with parapet, octagonal cupola with arched openings and dome, arched windows, pedimented east entry, side wing. Photos viewed (east, north). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 369.5 m², sources Microsoft ML Buildings. score 90 point-in-footprint, 370m2; identity confident. Anchor = footprint ring vertex-mean (-98.022908125, 36.47708595), never the NRHP point [-98.02290199999999, 36.477077000000065]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
