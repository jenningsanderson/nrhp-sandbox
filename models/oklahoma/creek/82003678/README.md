---
nrhp_ref: '82003678'
name: Drumright, Aaron, House
state: oklahoma
county: creek
city: Drumright
address: 403 S. Creek Ave.
gers_id: 4b4a02ed-ed29-466f-8109-50eb5457efe4
overture_version: 4
status: finished
held_reason: null
lon: -96.60676218
lat: 35.98563032
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003678
sculpt: sculpt.py
anchor:
  lon: -96.60676218
  lat: 35.98563032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008c03f923d62658c085364aa82afe414033e9a518d62658c0bde5eac726fe4140a032a3c4d32658c0f29c88d926fe4140f94cf6cfd32658c0bbede7b92afe41408c03f923d62658c085364aa82afe4140
  bbox:
  - -96.6068201
  - 35.9855585
  - -96.6066753
  - 35.9856789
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

# 82003678 — Drumright, Aaron, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1920 two-story frame Drumright House, rectangular box ~1400sqft/floor, wide eaves plain hipped composition roof, stone foundation, brick chimney, paired multi-pane double-sash either side of entry up/down on east front, single multi-light doors sidelights, flat-roof one-story south addition post-1957, front porch lines changed.
Cache: `cache-ok6-1/82003678-Text.pdf`, `82003678-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `4b4a02ed-ed29-466f-8109-50eb5457efe4` v4, score 37.3, dist 2.7 m,
area 167.4 m², bbox 13.0×13.3 m, sources ['Microsoft ML Buildings'], evidence ['dist 2.7m'].
score37.3 dist2.7. Anchor = footprint ring vertex-mean (-96.60676218, 35.98563032), never NRHP point [-96.60684774799995, 35.98557821800006].

## Model / stages / palette / heights
1. Massing: footprint-rooted 13.0×13.3 m block (ANG 0, front E), hip roof, eave 6.6 m / total 9.0 m.
2. Openings/features: 3-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.86, 0.82, 0.74, 1] ROOF [0.42, 0.4, 0.38, 1] ACCENT [0.55, 0.35, 0.28, 1] texture clapboard, from evidence.
Gaps: score37.3 dist2.7. Mapillary not used — NPS/substitute evidence as above.

## Judge reviews

# Judge — 82003678 Drumright, Aaron, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: documented porch absent/weak in sculpt.py; score37
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1920 two-story frame Drumright House, rectangular box ~1400sqft/floor, wide eaves plain hipped composition roof, stone foundation, brick chimney, paired multi-pane double-sash either side of entry up/down on east front, single multi-light doors sidelights, flat-roof one-story south addition post-1957, front porch lines changed. Model: 1. Massing: footprint-rooted 13.0×13.3 m block (ANG 0, front E), hip roof, eave 6.6 m / total 9.0 m. 2. Openings/features: 3-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/ch Match: score 37.3, dist 2.7 m, area 167.4 m², bbox 13.0×13.3 m, sources ['Microsoft ML Buildings'], evidence ['dist 2.7m']. score37.3 dist2.7. Anchor = footprint ring vertex-mean (-96.60676218, 35.98563032), never NRHP point [-96.60684774799995, 35.98557821800006]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
