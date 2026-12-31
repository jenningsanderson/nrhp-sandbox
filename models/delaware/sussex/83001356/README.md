---
nrhp_ref: '83001356'
name: Milford Railroad Station
state: delaware
county: sussex
city: Milford
address: DE 36
gers_id: c17a631c-e77f-43fb-b460-d8aacc7791da
overture_version: 2
status: finished
lon: -75.43214128333334
lat: 38.91076213333333
eave_height_m: 4.3
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001356
anchor:
  lon: -75.43214128333334
  lat: 38.91076213333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000081fb4b9ca6db52c067ccc9309374434044a91842a9db52c0897c975297744340a93ddb59aadb52c060d50fa0957443402de0af13a8db52c0bb5a931392744340397760a5a7db52c05605b4be92744340bc862a46a7db52c0d9cf62299274434081fb4b9ca6db52c067ccc93093744340
  bbox:
  - -75.4322724
  - 38.9107079
  - -75.4320441
  - 38.910868
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 69f5baa0-1398-4438-a026-3b667d9e7c99
  judge_agent: 3f2dda6c-67e9-472d-b7b3-71880cc23fa8
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001356 — Milford Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Brick 1-story 5-bay modified Italianate station, hip roof extended overhangs, metal flue pipes, 6/6 sash + fanlights under relieving arches, entrance same form, baggage door track side, brick pilasters between openings/corners, small one-opening wing south corner, marble plaque west end. Photo p.1 viewed (long facade + end, deep overhang).

Match decision: top candidate chosen, exact-ish Overture name 'Historic Milford Railroad Station', name-sim 0.84. Long axis NW-SE along tracks (u=-45deg); east-end narrower block read as small wing (side inferred). Anchor unverified.

Identity confidence: high — named footprint 7.8m from point, elongated station plan matches photo. Chosen GERS c17a631c-e77f-43fb-b460-d8aacc7791da v2,
score 53.2, dist 7.8 m, area 151.7 m2,
Overture height 3.4111521244049072, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Historic Milford Railroad Station',
evidence ['dist 7.8m', "name-sim 0.84 'Historic Milford Railroad Station'"]. NRHP point [-75.43203692799995, 38.910650436000026] (never the anchor).
Anchor = footprint ring vertex-mean (-75.43214128333334, 38.91076213333333), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 4.3 m, total 7.6 m. Eave 4.3/hip ridge 7.0, flues 7.6 from photo; Overture height 3.41 below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

Final scores: 4.0/3.0/3.5/3.0/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Center entrance and baggage door overlap adjacent arched windows, and brick walls render tan rather than red brick.
footprintProblem: none

Identity: high (named 'Historic Milford Railroad Station' footprint, elongated plan matches photo). Justification: 1-story long brick station, deep-overhang hip roof, small end wing, five arched bays per long side, pilasters, plaque and flue pipes give correct silhouette/features. Opening regularity is marred by door/window overlaps and materials color is weak in render, but no category below 3 and footprint fit is strong. Passes at threshold.

Judge: separate critical judge J6, did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render with cached nomination text/photos.
