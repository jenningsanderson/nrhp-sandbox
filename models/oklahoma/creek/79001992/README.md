---
nrhp_ref: '79001992'
name: Bristow Presbyterian Church
state: oklahoma
county: creek
city: Bristow
address: 6th and Elm Sts.
gers_id: d516f73a-4381-47e6-acc6-f34c9e418d4c
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: assumptive 8.5m, nearest shed
  explicitly rejected; tower height OCR-uncertain'
lon: -96.39359383
lat: 35.83251008
eave_height_m: 7.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001992
sculpt: sculpt.py
anchor:
  lon: -96.39359383
  lat: 35.83251008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008dddf41d321958c0efce35278aea41401e62cd122e1958c0a708cb338aea41409bdfd5172e1958c05e786f568eea41406ac82e07301958c0b77bb94f8eea4140e745370c301958c0a3a2fb8392ea414041ed5cbd2f1958c03862d28492ea41406b6c0abf2f1958c020bea7cd93ea414057b08d78321958c0ba826dc493ea41402e31e076321958c09d6ffa6992ea414087d80528321958c0322fd16a92ea41408dddf41d321958c0efce35278aea4140
  bbox:
  - -96.3937055
  - 35.8323411
  - -96.3934371
  - 35.8326356
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting judge; identity_held: assumptive 8.5m, nearest
    shed explicitly rejected; tower height OCR-uncertain'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001992 — Bristow Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1922-23 Gothic stone Presbyterian church: L plan, 29x65ft sanctuary + 41x70ft three-story educational wing at right angles, bell tower (~60ft, OCR) in crook of L, narthex+porte-cochere, Carthage marble/Bedford stone walls, red tile steel-truss roof, Tiffany stained glass. Nearest 28m2 candidate rejected as shed; 540m2 L footprint chosen.
Cache: `cache-ok6-1/79001992-Text.pdf`, `79001992-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `d516f73a-4381-47e6-acc6-f34c9e418d4c` v2, score 31.5, dist 8.5 m,
area 540.7 m², bbox 24.2×32.6 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 8.5m'].
identity_held: assumptive 8.5m, nearest shed explicitly rejected; tower height OCR-uncertain. Anchor = footprint ring vertex-mean (-96.39359383, 35.83251008), never NRHP point [-96.39344750699996, 35.83265196000008].

## Model / stages / palette / heights
1. Massing: footprint-rooted 24.2×32.6 m block (ANG 0, front N), gable_v roof, eave 7.0 m / total 11.5 m.
2. Openings/features: 4-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.72, 0.64, 0.52, 1] ROOF [0.55, 0.25, 0.2, 1] ACCENT [0.85, 0.8, 0.7, 1] texture stone, from evidence.
Gaps: identity_held: assumptive 8.5m, nearest shed explicitly rejected; tower height OCR-uncertain. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("identity/footprint held: assumptive 8.5m, nearest shed explicitly rejected; tower height OCR-uncertain") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79001992 Bristow Presbyterian Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive 8.5m, nearest shed explicitly rejected; tower height OCR-uncertain
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1922-23 Gothic stone Presbyterian church: L plan, 29x65ft sanctuary + 41x70ft three-story educational wing at right angles, bell tower (~60ft, OCR) in crook of L, narthex+porte-cochere, Carthage marble/Bedford stone walls, red tile steel-truss roof, Tiffany stained glass. Nearest 28m2 candidate rejected as shed; 540m2 L footprint chosen. Model: 1. Massing: footprint-rooted 24.2×32.6 m block (ANG 0, front N), gable_v roof, eave 7.0 m / total 11.5 m. 2. Openings/features: 4-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/ban Match: score 31.5, dist 8.5 m, area 540.7 m², bbox 24.2×32.6 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 8.5m']. identity_held: assumptive 8.5m, nearest shed explicitly rejected; tower height OCR-uncertain. Anchor = footprint ring vertex-mean (-96.39359383, 35.83251008), never N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive 8.5m, nearest shed explicitly rejected; tower height OCR-uncertain
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
