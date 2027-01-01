---
nrhp_ref: 07000912
name: Bristow Firestone Service Station
state: oklahoma
county: creek
city: Bristow
address: 321 N. Main
gers_id: 008aa10d-472b-4a2d-9e60-beb324ccb8e1
overture_version: 2
status: finished
held_reason: null
lon: -96.39072233
lat: 35.83559913
eave_height_m: 5.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000912.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000912.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000912
sculpt: sculpt.py
anchor:
  lon: -96.39072233
  lat: 35.83559913
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000041005fc0011958c0a5017278f7ea41407cbcebc7011958c090d14bd6f2ea4140da5c9088041958c0b34b0ae2f2ea4140f8ba568c041958c014742090f0ea4140fafa100a001958c0b53dd57cf0ea4140123ddf05001958c01f8c33e1f2ea4140e992bb19ff1858c036ce01ddf2ea41405ad8d30eff1858c0987b9285f9ea41405e448078021958c07a34d593f9ea4140b142db7b021958c06440f67af7ea414041005fc0011958c0a5017278f7ea4140
  bbox:
  - -96.3909026
  - 35.8354641
  - -96.3905675
  - 35.8357415
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 07000912 — Bristow Firestone Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1929-30 Art Deco L-shaped single-story Firestone station, ~85x70ft, randomly patterned light brick, pilasters/parapets, four west service bays (two enclosed with fixed lites), projecting clipped-corner office ell west with tall stepped clerestory windows, five large multi-lite north windows, red-brick east/south, 25ft sign pole on apron. Section 7 read in full; photos PDF fetched (render slow, text canonical).
Cache: `cache-ok6-1/07000912-Text.pdf`, `07000912-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `008aa10d-472b-4a2d-9e60-beb324ccb8e1` v2, score 39.1, dist 0.9 m,
area 556.9 m², bbox 30.2×30.7 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.9m'].
office ell/clipped corners simplified. Anchor = footprint ring vertex-mean (-96.39072233, 35.83559913), never NRHP point [-96.39060830399995, 35.83552881700007].

## Model / stages / palette / heights
1. Massing: footprint-rooted 30.2×30.7 m block (ANG 0, front W), flat roof, eave 5.0 m / total 5.6 m.
2. Openings/features: 4-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.8, 0.72, 0.58, 1] ROOF [0.45, 0.4, 0.36, 1] ACCENT [0.55, 0.3, 0.22, 1] texture brick, from evidence.
Gaps: office ell/clipped corners simplified. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): ribbon/clerestory glazing band across front; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("service bays, clipped-corner office ell and stepped clerestory weak in flat-slab render") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 07000912 Bristow Firestone Service Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: service bays, clipped-corner office ell and stepped clerestory weak in flat-slab render
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1929-30 Art Deco L-shaped single-story Firestone station, ~85x70ft, randomly patterned light brick, pilasters/parapets, four west service bays (two enclosed with fixed lites), projecting clipped-corner office ell west with tall stepped clerestory windows, five large multi-lite north windows, red-brick east/south, 25ft sign pole on apron. Section 7 read in full; photos PDF fetched (render slow, text canonical). Model: 1. Massing: footprint-rooted 30.2×30.7 m block (ANG 0, front W), flat roof, eave 5.0 m / total 5.6 m. 2. Openings/features: 4-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/c Match: score 39.1, dist 0.9 m, area 556.9 m², bbox 30.2×30.7 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.9m']. office ell/clipped corners simplified. Anchor = footprint ring vertex-mean (-96.39072233, 35.83559913), never NRHP point [-96.39060830399995, 35.83552881700007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: service bays, clipped-corner office ell and stepped clerestory weak in flat-slab render
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
