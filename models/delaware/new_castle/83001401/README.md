---
nrhp_ref: '83001401'
name: New Castle Leather Raw Stock Warehouse
state: delaware
county: new_castle
city: Wilmington
address: 14th and Poplar Sts.
gers_id: 27cb0a8a-962a-4aef-ae37-cc52a88f8e6b
overture_version: 1
status: finished
lon: -75.54086516999999
lat: 39.74692776
eave_height_m: 12.6
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001401
anchor:
  lon: -75.54086516999999
  lat: 39.74692776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006fb88fdc9ae252c008292e7d9edf4340abdc5559a5e252c0695abd1ea7df43407af02433a8e252c0bb8be6b79edf4340d3742ca59de252c0fb7f304b96df43404a1ef4119de252c0faa70afc97df4340451ca1559ce252c0e2adf36f97df434004bae5d99be252c0d56fcbec98df4340c9d2e2e79ae252c05ec367469adf434011887c3c99e252c006e0fa0b98df4340477364e597e252c02d67a5ff9bdf43406fb88fdc9ae252c008292e7d9edf4340
  bbox:
  - -75.5415161
  - 39.7467741
  - -75.540521
  - 39.7472876
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 83001401 — New Castle Leather Raw Stock Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: 'rectangular 100' wide x 200' deep... five-bay facade is three stories high'; loading dock/awning, triple sash, diamond pilaster designs, east rear four stories, waste chute, 1960s storage room, ten-bay sides, elevator shafts/flagpoles. Photos pp.3,5 confirm cream walls, huge sash, cornice.

## Match decision

Top candidate: point-in-footprint, Overture name 'Kaumagraph Building' is the nomination common name; 62x32 m footprint = text dimensions. Stepped east addition modelled as low storage.
Chosen GERS 27cb0a8a-962a-4aef-ae37-cc52a88f8e6b v1, score 90.0, dist 0.0 m,
area 2282.3 m2, Overture height None, sources ['OpenStreetMap'],
name 'Kaumagraph Building', evidence ['point-in-footprint', 'dist 0.0m'].
NRHP point [-75.54144996199994, 39.74704036000003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54086516999999, 39.74692776), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

62x32 m three-story flat-roof block, 5-bay west facade, 10-bay sides, loading dock awning, east low additions, elevator shafts.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/pilasters/chimneys/dormers as documented; lettering not modelled.

Heights: eave 12.6 m, total 15.5 m. Three stories (four at exposed-basement east rear): parapet 12.6 m, elevator shafts 15.0 m, flagpoles 15.5 m from Photos pp.3,5 and 100x200 ft plan; no Overture height.
Uncertainties: East addition internal subdivision inferred from footprint steps; lettering not modelled; basement level only expressed at east rear.

## Judge reviews

# Judge — 83001401 New Castle Leather Raw Stock Warehouse (NJ23, separate critical judge)

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: East waste-chute/storage steps are generalized low blocks obscuring the four-story east rear, and triple industrial sash are merged into single wide openings.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: 62x32 m flat-roof three-story block matches the text's 100x200 ft plan; five-bay west facade with end entries and central loading-dock bays, ten-bay sides, regular pilaster rhythm, cornice/floor bands, dock awning, two elevator shafts and flagpoles are all modelled. Diamond pilaster ornaments are plain accent boxes rather than diamonds, and lettering is absent. Materials: WALL palette [0.85,0.80,0.68] brick texture (embedded texture mean RGB 210,196,167; wall has baseColorTexture, no baseColorFactor — renderer pale default disregarded) gives the documented cream-painted walls, roof baseColorFactor [0.42,0.42,0.44], trim [0.88,0.83,0.72]; unpainted brick spandrel panels under windows are not distinguished. Stepped east footprint is filled by the low additions.
Identity: Confirmed — point-in-footprint and Overture name 'Kaumagraph Building' is the nomination's common name; dimensions converge. Window/bay regularity is correct for a Commercial Style warehouse; no regression.
