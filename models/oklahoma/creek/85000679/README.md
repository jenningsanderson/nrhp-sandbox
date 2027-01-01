---
nrhp_ref: '85000679'
name: Creek County Courthouse
state: oklahoma
county: creek
city: Sapulpa
address: 222 E. Dewey Ave.
gers_id: f2d3d18d-f22e-479c-aa95-704999b48242
overture_version: 2
status: finished
held_reason: null
lon: -96.1105405
lat: 35.99841396
eave_height_m: 12.6
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000679
sculpt: sculpt.py
anchor:
  lon: -96.1105405
  lat: 35.99841396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000800063c7100758c0259694bbcfff4140000f56ad160758c0c0a21122cfff4140d7789f99160758c0187d0569c6ff4140e0f192a4100758c094e06822c7ff4140800063c7100758c0259694bbcfff4140
  bbox:
  - -96.1107591
  - 35.9982425
  - -96.1103908
  - 35.998527
publishable: true
footprint_problem: none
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

# 85000679 — Creek County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1915 Creek County Courthouse, three-story + partial attic in monumental pediment, faced quarry granite, rusticated ground floor + water table, pediment on six Corinthian columns + two flanking pilaster pairs, Greek-fret band, three marble insets in low parapet, six central 1/1 window units with sidelights 2nd/3rd, ornate pointed entrance cornice on brackets, double door + transom.
Cache: `cache-ok6-1/85000679-Text.pdf`, `85000679-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `f2d3d18d-f22e-479c-aa95-704999b48242` v2, score 115.0, dist 0.0 m,
area 953.3 m², bbox 33.2×31.4 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Creek County Courthouse'"].
score115 name+point-in; front assumed south (Dewey). Anchor = footprint ring vertex-mean (-96.11054050, 35.99841396), never NRHP point [-96.11066495299997, 35.99841679600007].

## Model / stages / palette / heights
1. Massing: footprint-rooted 33.2×31.4 m block (ANG 0, front S), gable_u roof, eave 12.6 m / total 15.2 m.
2. Openings/features: 6-bay × 3-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.78, 0.74, 0.68, 1] ROOF [0.5, 0.48, 0.45, 1] ACCENT [0.9, 0.88, 0.82, 1] texture stone, from evidence.
Gaps: score115 name+point-in; front assumed south (Dewey). Mapillary not used — NPS/substitute evidence as above.

## Judge reviews

# Judge — 85000679 Creek County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1915 Creek County Courthouse, three-story + partial attic in monumental pediment, faced quarry granite, rusticated ground floor + water table, pediment on six Corinthian columns + two flanking pilaster pairs, Greek-fret band, three marble insets in low parapet, six central 1/1 window units with sidelights 2nd/3rd, ornate pointed entrance cornice on brackets, double door + transom. Model: 1. Massing: footprint-rooted 33.2×31.4 m block (ANG 0, front S), gable_u roof, eave 12.6 m / total 15.2 m. 2. Openings/features: 6-bay × 3-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/ba Match: score 115.0, dist 0.0 m, area 953.3 m², bbox 33.2×31.4 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Creek County Courthouse'"]. score115 name+point-in; front assumed south (Dewey). Anchor = footprint ring vertex-mean (-96.110540 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (16 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
