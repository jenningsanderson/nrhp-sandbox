---
nrhp_ref: '93001336'
name: American Legion Hut
state: oklahoma
county: oklahoma
city: Edmond
address: Jct. of Fifth and Little Sts., SW corner
gers_id: cc876719-3553-4a5d-b8f5-a2b60d43deec
overture_version: 3
status: finished
held_reason: null
lon: -97.48008654
lat: 35.6501829
eave_height_m: 4.5
total_height_m: 7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001336
sculpt: sculpt.py
anchor:
  lon: -97.48008654
  lat: 35.6501829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007d6d4782ba5e58c09a97c3ee3bd34140350301d7ba5e58c05b4a4c0636d3414012d1f93aba5e58c00219f0e835d3414071f03b3cba5e58c08511b17735d341408f68a78bb95e58c07fdeaf5d35d34140ee70e07ab95e58c044ac59c235d341401e3d34e2b85e58c050b637ae35d34140f54a5986b85e58c0f310d77b3bd3414013c0289cb85e58c094089e8c3bd34140ef456a90b85e58c016855d143dd34140bee9a749ba5e58c0529d0e643dd34140dc5e775fba5e58c02f579aef3bd341407d6d4782ba5e58c09a97c3ee3bd34140
  bbox:
  - -97.4801538
  - 35.6500661
  - -97.4800125
  - 35.650311
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 93001336 — American Legion Hut

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story rectangular sandstone Craftsman Legion Hut, 60 ft N-S x 30 ft E-W, main entrance south, front-gabled roof with rear shed extension, open eaves, central gabled porch with round emblem, paired windows flanking entry in photo.

## Match decision

Chosen GERS `cc876719-3553-4a5d-b8f5-a2b60d43deec` v3, score 90.0, dist 0.0 m,
area 273.8 m², candidate name 'Christ Reformed Baptist Church', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Footprint larger than 60x30 ft plan; modelled documented plan centred in footprint.
Anchor = footprint ring vertex-mean (-97.48008654, 35.65018290), never the NRHP point
(-97.48004285099995, 35.65010556800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.9×17.9 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 3 front bays, 5 side bays, 1 floor(s), rect openings, centred entry.
3. Refinement: documented features (porch,steps,disc); sign lettering not modelled.

Heights eave 4.5 m / total 7 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 93001336 American Legion Hut
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: documented porch absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story rectangular sandstone Craftsman Legion Hut, 60 ft N-S x 30 ft E-W, main entrance south, front-gabled roof with rear shed extension, open eaves, central gabled porch with round emblem, paired windows flanking entry in photo. Model: 1. Massing: footprint-rooted 8.9×17.9 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 3 front bays, 5 side bays, 1 floor(s), rect openings, centred entry. 3. Refinement: documented features (porch,steps,disc); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 273.8 m², candidate name 'Christ Reformed Baptist Church', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Footprint larger than 60x30 ft plan; modelled documented plan centred in footprint. Anchor = footprint ring vertex-mean (-97.48008654, 35.65018290), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
