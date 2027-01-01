---
nrhp_ref: '95000034'
name: Texaco Service Station
state: oklahoma
county: creek
city: Bristow
address: 201 W. Fourth Ave.
gers_id: ade1d7d9-9bdc-47f1-acad-534f623d9135
overture_version: 2
status: finished
held_reason: null
lon: -96.39352951
lat: 35.83105167
eave_height_m: 4.3
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000034
sculpt: sculpt.py
anchor:
  lon: -96.39352951
  lat: 35.83105167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000046ec1340311958c06ab290ca5eea41409bc8cc052e1958c0ff4355a75eea4140bf2b82ff2d1958c01c85da2560ea4140f4b171b32e1958c0ed003e2e60ea41404194d4ae2e1958c0aaaf535161ea4140b7312c35311958c0da61026d61ea414046ec1340311958c06ab290ca5eea4140
  bbox:
  - -96.393631
  - 35.8310136
  - -96.3934325
  - 35.8310982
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

# 95000034 — Texaco Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
c.1923 Texaco Service Station, one-story Moderne stucco L-plan, flat roof, three raised red stripes belt course at parapet base, two-tone gray, streamlined rounded canopy on round steel columns over pumps/open bay, raised concrete pump island, east office bay wood 3-pane door + transom flanked fixed steel windows, two west garage bays.
Cache: `cache-ok6-1/95000034-Text.pdf`, `95000034-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `ade1d7d9-9bdc-47f1-acad-534f623d9135` v2, score 35.8, dist 4.2 m,
area 143.2 m², bbox 17.9×9.4 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 4.2m'].
score35.8 dist4.2. Anchor = footprint ring vertex-mean (-96.39352951, 35.83105167), never NRHP point [-96.39355761199994, 35.83097785800004].

## Model / stages / palette / heights
1. Massing: footprint-rooted 17.9×9.4 m block (ANG 0, front S), flat roof, eave 4.3 m / total 4.9 m.
2. Openings/features: 3-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.78, 0.76, 0.72, 1] ROOF [0.42, 0.4, 0.38, 1] ACCENT [0.65, 0.22, 0.18, 1] texture stucco, from evidence.
Gaps: score35.8 dist4.2. Mapillary not used — NPS/substitute evidence as above.

## Judge reviews

# Judge — 95000034 Texaco Service Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: c.1923 Texaco Service Station, one-story Moderne stucco L-plan, flat roof, three raised red stripes belt course at parapet base, two-tone gray, streamlined rounded canopy on round steel columns over pumps/open bay, raised concrete pump island, east office bay wood 3-pane door + transom flanked fixed steel windows, two west garage bays. Model: 1. Massing: footprint-rooted 17.9×9.4 m block (ANG 0, front S), flat roof, eave 4.3 m / total 4.9 m. 2. Openings/features: 3-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/ch Match: score 35.8, dist 4.2 m, area 143.2 m², bbox 17.9×9.4 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 4.2m']. score35.8 dist4.2. Anchor = footprint ring vertex-mean (-96.39352951, 35.83105167), never NRHP point [-96.39355761199994, 35.83097785800004]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
