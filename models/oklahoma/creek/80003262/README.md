---
nrhp_ref: '80003262'
name: McClung House
state: oklahoma
county: creek
city: Sapulpa
address: 708 S. Main St.
gers_id: 8bf153fd-5863-4374-b4c5-cdc87452c7f8
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: assumptive nearest 11.8m, score28.2;
  footprint squarer than 31x58ft plan'
lon: -96.11418648
lat: 35.99068774
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003262
sculpt: sculpt.py
anchor:
  lon: -96.11418648
  lat: 35.99068774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef2312e04f0758c0141d6e2ccdfe4140265a4d324d0758c0020ea14acdfe41405b11eb434d0758c00044b060d1fe414024dbaff14f0758c0a7125443d1fe4140ef2312e04f0758c0141d6e2ccdfe4140
  bbox:
  - -96.1142544
  - 35.9906364
  - -96.1140867
  - 35.9907647
publishable: false
footprint_problem: none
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
    noted, iteration continues; awaiting judge; identity_held: assumptive nearest
    11.8m, score28.2; footprint squarer than 31x58ft plan'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003262 — McClung House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1909 two-story frame/clapboard McClung House, 31x58ft incl porches, sandstone foundation, Boston hip-and-ridge roof flared at eaves, gabled dormers three sides (curved-wall front dormer), full front entrance porch Ionic columns/balustrade, bay east, oriel west, three brick chimneys stone caps, double-hung sash.
Cache: `cache-ok6-1/80003262-Text.pdf`, `80003262-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `8bf153fd-5863-4374-b4c5-cdc87452c7f8` v4, score 28.2, dist 11.8 m,
area 203.2 m², bbox 15.1×14.2 m, sources ['Microsoft ML Buildings'], evidence ['dist 11.8m'].
identity_held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan. Anchor = footprint ring vertex-mean (-96.11418648, 35.99068774), never NRHP point [-96.11438399699995, 35.99071046900008].

## Model / stages / palette / heights
1. Massing: footprint-rooted 15.1×14.2 m block (ANG 0, front S), hip roof, eave 6.4 m / total 9.2 m.
2. Openings/features: 4-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.88, 0.85, 0.78, 1] ROOF [0.4, 0.36, 0.33, 1] ACCENT [0.6, 0.5, 0.42, 1] texture clapboard, from evidence.
Gaps: identity_held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003262 McClung House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1909 two-story frame/clapboard McClung House, 31x58ft incl porches, sandstone foundation, Boston hip-and-ridge roof flared at eaves, gabled dormers three sides (curved-wall front dormer), full front entrance porch Ionic columns/balustrade, bay east, oriel west, three brick chimneys stone caps, double-hung sash. Model: 1. Massing: footprint-rooted 15.1×14.2 m block (ANG 0, front S), hip roof, eave 6.4 m / total 9.2 m. 2. Openings/features: 4-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/ch Match: score 28.2, dist 11.8 m, area 203.2 m², bbox 15.1×14.2 m, sources ['Microsoft ML Buildings'], evidence ['dist 11.8m']. identity_held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan. Anchor = footprint ring vertex-mean (-96.11418648, 35.99068774), never NRHP point [-96.11438 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
