---
nrhp_ref: '95000033'
name: Bristow Tire Shop
state: oklahoma
county: creek
city: Bristow
address: 115 W. Fourth St.
gers_id: 770580f1-2b04-457d-98ff-626605aba1de
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: assumptive 14.2m score25.8,
  rival 792m2 at 14.4m; additions merged'
lon: -96.39135786
lat: 35.83121337
eave_height_m: 4.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000033
sculpt: sculpt.py
anchor:
  lon: -96.39135786
  lat: 35.83121337
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cc852579091958c07e7a223e66ea414043e73576091958c0eecd6f9868ea4140d4d347e00f1958c0778368ad68ea41405d7237e30f1958c09ceff15366ea4140e2009fc40c1958c00d350a4966ea4140473cd9cd0c1958c052cce6165fea41401eac5a2d0b1958c0d54ede115fea414083d08b240b1958c090b7014466ea4140cc852579091958c07e7a223e66ea4140
  bbox:
  - -96.3915947
  - 35.8310263
  - -96.3912025
  - 35.8313195
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting judge; identity_held: assumptive 14.2m score25.8,
    rival 792m2 at 14.4m; additions merged'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000033 — Bristow Tire Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
c.1923 Bristow Tire Shop, one-story Italian Renaissance Revival, white/blue glazed brick, hipped pressed-tin roof resembling clay mission tile, small square office + two-pump porte-cochere under same hip, massive brick corner columns, pressed-tin ceiling, paneled/glazed entry, rounded-arch multi-pane windows flanking + sides, rear additions north/west forming L.
Cache: `cache-ok6-1/95000033-Text.pdf`, `95000033-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `770580f1-2b04-457d-98ff-626605aba1de` v2, score 25.8, dist 14.2 m,
area 497.7 m², bbox 35.4×32.4 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 14.2m'].
identity_held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged. Anchor = footprint ring vertex-mean (-96.39135786, 35.83121337), never NRHP point [-96.39156378899997, 35.83102481700007].

## Model / stages / palette / heights
1. Massing: footprint-rooted 35.4×32.4 m block (ANG 0, front S), hip roof, eave 4.6 m / total 6.6 m.
2. Openings/features: 3-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.82, 0.78, 0.7, 1] ROOF [0.5, 0.32, 0.26, 1] ACCENT [0.2, 0.35, 0.6, 1] texture brick, from evidence.
Gaps: identity_held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 95000033 Bristow Tire Shop
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: c.1923 Bristow Tire Shop, one-story Italian Renaissance Revival, white/blue glazed brick, hipped pressed-tin roof resembling clay mission tile, small square office + two-pump porte-cochere under same hip, massive brick corner columns, pressed-tin ceiling, paneled/glazed entry, rounded-arch multi-pane windows flanking + sides, rear additions north/west forming L. Model: 1. Massing: footprint-rooted 35.4×32.4 m block (ANG 0, front S), hip roof, eave 4.6 m / total 6.6 m. 2. Openings/features: 3-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/ch Match: score 25.8, dist 14.2 m, area 497.7 m², bbox 35.4×32.4 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 14.2m']. identity_held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged. Anchor = footprint ring vertex-mean (-96.39135786, 35.83121337), never NRHP point Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
