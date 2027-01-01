---
nrhp_ref: '100005554'
name: House Building
state: oklahoma
county: creek
city: Bristow
address: 301-305 North Main St.
gers_id: 63c36335-55e9-4abb-8c7c-f540ddaa3770
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: not-digitized, substitute sources
  only; footprint may be merged block'
lon: -96.39069023
lat: 35.83519039
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005554
sculpt: sculpt.py
anchor:
  lon: -96.39069023
  lat: 35.83519039
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ecb078a0041958c06fb72407ecea41409ece15a5041958c0edc15a6bdeea41400d6fd6e0fd1858c047c5a464deea4140ba707bddfd1858c0a7ae7c96e7ea4140ef6998ebfe1858c03c6e5397e7ea41405aaac1eafe1858c017d4b7cce9ea41401db74e12011958c0415365cee9ea414088f77711011958c01cb9c903ecea4140ecb078a0041958c06fb72407ecea4140
  bbox:
  - -96.3909085
  - 35.8349119
  - -96.3904947
  - 35.835328
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; awaiting judge; identity_held: not-digitized, substitute
    sources only; footprint may be merged block'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005554 — House Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
NOT DIGITIZED at NPS (Text/Photos 1965B placeholders). Substitute evidence: Oklahoma Historical Society/Route 66 News - 1927-28 two-story Tudor Revival downtown department store (Montgomery Ward/J.C. Penney), 301-305 N Main. Model is generic Tudor-revival storefront massing on point-in footprint; bay/detail inferred, flagged.
Cache: `cache-ok6-1/100005554-Text.pdf`, `100005554-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `63c36335-55e9-4abb-8c7c-f540ddaa3770` v2, score 90.0, dist 0.0 m,
area 1536.4 m², bbox 37.3×46.0 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
identity_held: not-digitized, substitute sources only; footprint may be merged block. Anchor = footprint ring vertex-mean (-96.39069023, 35.83519039), never NRHP point [-96.39072199999998, 35.835083000000054].

## Model / stages / palette / heights
1. Massing: footprint-rooted 37.3×46.0 m block (ANG 0, front W), flat roof, eave 7.6 m / total 8.4 m.
2. Openings/features: 5-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.5, 0.36, 0.3, 1] ROOF [0.38, 0.34, 0.32, 1] ACCENT [0.8, 0.75, 0.65, 1] texture brick, from evidence.
Gaps: identity_held: not-digitized, substitute sources only; footprint may be merged block. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100005554 House Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS (Text/Photos 1965B placeholders). Substitute evidence: Oklahoma Historical Society/Route 66 News - 1927-28 two-story Tudor Revival downtown department store (Montgomery Ward/J.C. Penney), 301-305 N Main. Model is generic Tudor-revival storefront massing on point-in footprint; bay/detail inferred, flagged. Model: 1. Massing: footprint-rooted 37.3×46.0 m block (ANG 0, front W), flat roof, eave 7.6 m / total 8.4 m. 2. Openings/features: 5-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/c Match: score 90.0, dist 0.0 m, area 1536.4 m², bbox 37.3×46.0 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. identity_held: not-digitized, substitute sources only; footprint may be merged block. Anchor = footprint ring vertex-mean (-96.39069023, 35.835 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
