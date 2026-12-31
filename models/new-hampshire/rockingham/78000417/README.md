---
nrhp_ref: 78000417
name: St. John's Church
state: new-hampshire
county: rockingham
city: Portsmouth
address: 105 Chapel St.
gers_id: 527b4b78-163d-4dcc-a09c-8a1dfe4db65b
overture_version: 2
status: finished
lon: -70.755379436
lat: 43.078598964
eave_height_m: 9.0
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000417
sculpt: sculpt.py
anchor:
  lon: -70.755379436
  lat: 43.078598964
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000df1225c657b051c08510ebe8138a4540d1c88c5c5cb051c08750a5660f8a45403cb02d4d5bb051c0d036ed180d8a4540a897ce3d5ab051c0181d35cb0a8a45409615d4015ab051c0cb7fed050b8a4540ebc0de6957b051c01dba8f920d8a4540c2024ea555b051c0405c284f0f8a4540162fbbcc55b051c0f8f1e1a30f8a454081446ee154b051c06f7e688b108a4540e08b8a9356b051c0eaa7493a148a45409ef5848057b051c0de5bec51138a4540df1225c657b051c08510ebe8138a4540
  bbox:
  - -70.7556373
  - 43.0784544
  - -70.7551807
  - 43.0787423
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 78000417 — St. John's Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1807 brick church about 61x88ft, gable roof, Flemish bond, west facade projecting central pavilion central doorway/Palladian window/lunette, flanking doorways and arched windows, rusticated limestone trim, ogee brick cornice/modillions, pediment; sides five rectangular 1st-floor windows, four arched 2nd + circular bull's-eye forward bay in blind arch; square brick belfry arched louvered openings, octagonal wooden lantern arched windows Ionic columns, faceted dome short spire banneret weathervane. Photo west front + tower; interior not modelled.

## Match decision

confident reassignment: REJECTED top a98bb106 'Saint John's Church Parish Hall' 437.9m2 south; chosen 527b4b78 named 'Saint John's Episcopal Church' 590.8m2 score44.9 dist12.9, 27x16m main body vs text 88x61ft plus east extension in footprint.
Chosen GERS `527b4b78-163d-4dcc-a09c-8a1dfe4db65b` v2, score 44.9, dist 12.9 m, area 590.8 m².
Identity: confident (named, parish hall rejected).
Anchor = footprint ring vertex-mean (-70.755379436, 43.078598964), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 34°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.

Heights eave 9.0 m / total 21.0 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 78000417 St. John's Church
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Lantern is a solid white cylinder under a pointed cone; rebuild as octagonal lantern with arched windows/Ionic columns, faceted dome and short spire
footprintProblem: complex
Brick gable-roofed body, projecting west pavilion with central door/Palladian window, flanking doors, and side pattern (5 rectangular, 4 arched, bull's-eye forward) follow Section 7 closely.
Square belfry with arched openings on all faces and banneret finial give the right silhouette sequence.
Detail defects: lunette window floats above pavilion wall top, east extension is blank, model underfills footprint north extent.
Named-church reassignment over parish hall is well evidenced; footprint complex due east extension.
