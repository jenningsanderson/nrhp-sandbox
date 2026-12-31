---
nrhp_ref: '74000456'
name: Phoenix Carnegie Library And Library Park
state: arizona
county: maricopa
city: Phoenix
address: 1101 W. Washington St.
gers_id: d283e824-da33-461e-bf91-da2e0aafa351
overture_version: 2
status: finished
held_reason: null
lon: -112.08700322
lat: 33.44765032
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000456
sculpt: sculpt.py
anchor:
  lon: -112.08700322
  lat: 33.44765032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000c18af8f392055cc0843f0d2950b94040738ef0ac93055cc0adbeba2a50b94040146faeab93055cc084cf7b084fb94040bab07fe893055cc06c8dad0c4fb94040e42f2dea93055cc0fd8117224cb94040554733bb93055cc0b58d9a0a4cb94040ba6b64b293055cc07a19c5724bb940409190926893055cc09e65715a4bb940404469143793055cc0636765564ab940405633c6e292055cc0fee9ab5049b940400e9e094d92055cc08dec4acb48b940404458439891055cc03431b84148b940408042e2c391055cc0ee7085c146b94040bca5e6bc90055cc0c4f1d7bf46b940404bd933958f055cc0f960be6147b940405e8f78688e055cc0cea78e554ab94040169bfb508e055cc00345871b4bb9404016f4835f8f055cc0804cc68c4bb9404087399c548f055cc0926f00474cb940401cb4571f8f055cc0265de96b4cb940401cb4571f8f055cc0d2c8e7154fb9404010c182458f055cc0433c122f4fb94040ec5dcd4b8f055cc0843f0d2950b94040b056ed9a90055cc013faf43350b94040e6f6819a90055cc0604f858950b9404015a6947c91055cc0309dd66d50b94040508d976e92055cc00c512a8650b94040c705b17d92055cc0d73d682c50b94040c18af8f392055cc0843f0d2950b94040
  bbox:
  - -112.087153
  - 33.4474716
  - -112.0868113
  - 33.4477703
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 74000456 — Phoenix Carnegie Library And Library Park

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1908 Phoenix Carnegie Library red brick 12in walls, imposing entrance ten cement steps flanked two large columns, low hip roof, central low drum, arched entrance, entablature (Section 7 + Photos viewed). South curved reading-room extent in footprint. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `d283e824-da33-461e-bf91-da2e0aafa351` v2, score 104.8, dist 0.0 m,
area 741 m2, name Carnegie Public Library. score104.8 point-in+name Carnegie Public Library.
Anchor = footprint ring vertex-mean (-112.08700322, 33.44765032), never NRHP point [-112.08682349999998, 33.44760336500008].
Held/identity: identity confident.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 6.8 m / total 9.6 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 74000456 (Maricopa, tranche az8-4)

Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: south curved reading-room extent is a faceted prism with a floating-looking south opening shard on its diagonal edge; entrance porch is shallow with thin posts rather than ten steps flanked by two large columns
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Red-brick TEXTURE/palette, low hip roof in pale material matching the photo, central low drum with cone cap, entablature band, arched entrance and regular tall strip-panel windows north/east/west read as the Carnegie Library; model bbox 31.5x32.8m vs footprint 31.7x33.0m, identity point-in-footprint with name. Apse prism fills the south footprint extent but its cap is a flat pale roof slab and its south opening sits inside the diagonal wall plane in sculpt.py. Entrance steps are a single slab, signage absent (correctly not faked).

Regression/detail check: Regression/detail: openings regular, drum seated, no detached porch; apse opening placement is the shard/detail issue. candidate==stage-3 hash verified.
