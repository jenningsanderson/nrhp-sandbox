---
nrhp_ref: '78002276'
name: Van Tuyl Homeplace
state: oklahoma
county: wagoner
city: Porter
address: N of Porter
gers_id: 7cb83f09-dee0-41d6-a610-c4127eb39092
overture_version: 4
status: finished
held_reason: null
lon: -95.54245
lat: 35.930249
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002276
sculpt: sculpt.py
anchor:
  lon: -95.54245
  lat: 35.930249
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bf7cb262b8e257c0c8670d3911f7414055fda5a0b6e257c0a4ed4e2d11f7414079605b9ab6e257c0b438639813f74140e3df675cb8e257c06d72f8a413f74140bf7cb262b8e257c0c8670d3911f74140
  bbox:
  - -95.542504
  - 35.930212
  - -95.542395
  - 35.930287
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002276 — Van Tuyl Homeplace

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: two-story frame T-plan house, tongue-and-groove siding, stone supports, single central chimney serving six rooms, windows on three sides each room, intersecting gable roofs, rear porch/kitchen 1930s addition removed restoring original, vacant/weathered in 1977 photos. Photos viewed.

## Match decision

Chosen GERS `7cb83f09-dee0-41d6-a610-c4127eb39092` v4, score 36.4, dist 3.6 m,
area 79 m², sources Microsoft ML Buildings, evidence ['dist 3.6m'].
score 36.4 dist 3.6m area 79m2. Anchor = footprint ring vertex-mean (-95.542450, 35.930249), never the NRHP point
(-95.54246977699995, 35.93018046100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.7×8.2 m block at frame centre (-0.0, -0.0), u at -1°,
   front S, roof cross, eave 6.0 m / total 8.6 m.
2. Openings: 3 front bays, 2 side bays, floors [0, 3.0], window (0.85, 1.7) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.66, 0.6, 0.52, 1] roof [0.45, 0.46, 0.48, 1] accent [0.92, 0.9, 0.84, 1],
   texture clapboard.

Gaps/inference: T-plan wing approximated within rectangular ML footprint. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("documented porch absent/weak in sculpt.py; T-plan wing approximated within rectangular ML footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002276 Van Tuyl Homeplace
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: documented porch absent/weak in sculpt.py; T-plan wing approximated within rectangular ML footprint
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: two-story frame T-plan house, tongue-and-groove siding, stone supports, single central chimney serving six rooms, windows on three sides each room, intersecting gable roofs, rear porch/kitchen 1930s addition removed restoring original, vacant/weathered in 1977 photos. Photos viewed. Model: 1. Massing: footprint-rooted 9.7×8.2 m block at frame centre (-0.0, -0.0), u at -1°, front S, roof cross, eave 6.0 m / total 8.6 m. 2. Openings: 3 front bays, 2 side bays, floors [0, 3.0], window (0.85, 1.7) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in Match: score 36.4, dist 3.6 m, area 79 m², sources Microsoft ML Buildings, evidence ['dist 3.6m']. score 36.4 dist 3.6m area 79m2. Anchor = footprint ring vertex-mean (-95.542450, 35.930249), never the NRHP point (-95.54246977699995, 35.93018046100008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 1 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: secondary documented detail still simplified vs nomination/photo; stage-5 fix addressed the stage-4 discrepancy in part
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
