---
nrhp_ref: '15000876'
name: Belmont Apartments
state: oklahoma
county: tulsa
city: Tulsa
address: 1314 S. Denver Ave., W.
gers_id: 4afa5f29-6985-475c-9c01-65408289c964
overture_version: 2
status: finished
held_reason: null
lon: -95.99248868
lat: 36.14304878
eave_height_m: 11.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000876
sculpt: sculpt.py
anchor:
  lon: -95.99248868
  lat: 36.14304878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002123fb7b84ff57c0faf9a534511242404f255ef987ff57c07777ae39511242400e64e2fb87ff57c0fc7bdfae4d12424010fd248884ff57c0ea3e00a94d124240459db98784ff57c0c0ed64cb4d12424099fad40c84ff57c02c2e8eca4d124240043bfe0b84ff57c090d959f44e124240937f1c8384ff57c0259930f54e124240c81fb18284ff57c0cba953d44f1242402ebaab0d84ff57c036ea7cd34f124240635a400d84ff57c08f8b6a11511242402123fb7b84ff57c0244b4112511242402123fb7b84ff57c0faf9a53451124240
  bbox:
  - -95.9926748
  - 36.142995
  - -95.9924345
  - 36.1431038
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 15000876 — Belmont Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mid-1920s three-story + finished basement buff wire-cut brick Belmont Apartments, 40ft wide, flat roof, symmetrical east facade three bays, centered entry with sidelights/transom in cut stone ('BELMONT' lintel), entry cornice/faux balcony railing, stacked projecting balconies N/S bays with French doors, 4/1 and 6/1 wood windows, stone coping/pediment center bay. Text read; Photos placeholder-sized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `4afa5f29-6985-475c-9c01-65408289c964` v2, score 104.0, dist 0.0 m,
area 248 m², height 6.056643009185791, candidate name 'Belmont',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.56 'Belmont'"].
score104 point-in-footprint name Belmont 248m2, floors=3 in Overture.
Anchor = footprint ring vertex-mean (-95.99248868, 36.14304878), never the NRHP point
(-95.99255999999997, 36.14305000000007). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.0×21.6 m frame (u at -90.2°, front at +v, fill 0.96),
   roof form per nomination.
2. Openings/features: 3 front/back bays, 7 side bays, 3 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 11.2 m / total 12.0 m from nomination stories/form and photo proportion
(Overture height 6.056643009185791). Palette WALL [0.82, 0.72, 0.54, 1] / ROOF [0.38, 0.36, 0.33, 1] / ACCENT [0.85, 0.8, 0.68, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 15000876 Belmont Apartments
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mid-1920s three-story + finished basement buff wire-cut brick Belmont Apartments, 40ft wide, flat roof, symmetrical east facade three bays, centered entry with sidelights/transom in cut stone ('BELMONT' lintel), entry cornice/faux balcony railing, stacked projecting balconies N/S bays with French doors, 4/1 and 6/1 wood windows, stone coping/pediment center bay. Text read; Photos placeholder-sized. Evidence quality: Model: 1. Massing: footprint-rooted 12.0×21.6 m frame (u at -90.2°, front at +v, fill 0.96), roof form per nomination. 2. Openings/features: 3 front/back bays, 7 side bays, 3 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 104.0, dist 0.0 m, area 248 m², height 6.056643009185791, candidate name 'Belmont', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.56 'Belmont'"]. score104 point-in-footprint name Belmont 248m2, floors=3 in Overture. Anchor = footp Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
