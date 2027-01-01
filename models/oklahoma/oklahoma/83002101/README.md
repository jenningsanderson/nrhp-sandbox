---
nrhp_ref: '83002101'
name: Luster, Melvin F., House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 300 3rd St., NE
gers_id: 91bf3c62-4a7e-40fd-b505-e87a17d1b85d
overture_version: 2
status: finished
held_reason: null
lon: -97.50717112
lat: 35.47042349
eave_height_m: 8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002101
sculpt: sculpt.py
anchor:
  lon: -97.50717112
  lat: 35.47042349
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000007787709736058c0505a136635bc414030e01bf9726058c0ee3f321d3abc41408fcb1363746058c0a779c7293abc41405326906d746058c0f04ba20337bc4140d02dcfde746058c0d809d40737bc4140ca11d7d6746058c024e3625639bc4140f9307bd9766058c0ef59d76839bc414082cf6adc766058c078cd508138bc41404c74f112776058c0a24cfe8238bc41405eb1d018776058c091e744cc36bc4140ff4c73e1766058c0d2a8c0c936bc41401cab39e5766058c0df420d9535bc414052befb3e776058c09d81919735bc41403a7c2d43776058c05018946934bc414047301f5a756058c01b61f65734bc414053510658756058c0090a720635bc4140eea29ef4746058c0b50b170335bc41408f835cf3746058c08511b17735bc414007787709736058c0505a136635bc4140
  bbox:
  - -97.5072792
  - 35.4703474
  - -97.5070174
  - 35.470525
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

# 83002101 — Luster, Melvin F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story red-brick house 1926, running bond/soldier courses, 6/1 sash single/paired/triple, covered arched porch on unfluted columns with limestone keystones, dentils/limestone sills, tile hip roof in photo, side porte-cochere.

## Match decision

Chosen GERS `91bf3c62-4a7e-40fd-b505-e87a17d1b85d` v2, score 90.0, dist 0.0 m,
area 333.5 m², candidate name None, sources ['Esri Community Maps', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.50717112, 35.47042349), never the NRHP point
(-97.50723501899995, 35.47049534400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.7×19.6 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 4 side bays, 2 floor(s), rect openings, centred entry.
3. Refinement: documented features (porch,chimney,dormer); sign lettering not modelled.

Heights eave 8 m / total 10.6 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002101 Luster, Melvin F., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story red-brick house 1926, running bond/soldier courses, 6/1 sash single/paired/triple, covered arched porch on unfluted columns with limestone keystones, dentils/limestone sills, tile hip roof in photo, side porte-cochere. Model: 1. Massing: footprint-rooted 23.7×19.6 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 5 front bays, 4 side bays, 2 floor(s), rect openings, centred entry. 3. Refinement: documented features (porch,chimney,dormer); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 333.5 m², candidate name None, sources ['Esri Community Maps', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.50717112, 35.47042349), never the NRHP point (-97.50723501899995, 35.47049534400003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
