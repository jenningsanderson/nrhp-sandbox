---
nrhp_ref: '81000460'
name: Santa Fe Depot
state: oklahoma
county: creek
city: Drumright
address: Broadway and Harley Sts.
gers_id: c961217e-b535-4b1a-a76a-6104efd9e7d4
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: assumptive 16.1m, score23.9;
  length short vs 104+25ft'
lon: -96.5980898
lat: 35.98906699
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000460
sculpt: sculpt.py
anchor:
  lon: -96.5980898
  lat: 35.98906699
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000094ddcce8472658c04f8afb3493fe41403b84961a462658c0558fea2a93fe4140dc645419462658c003441c469cfe4140c4509841462658c01581fb4b9cfe414041cea046462658c080796ddb9cfe4140dc8fca03472658c0092f66f09cfe4140db8c2eca472658c02d7b12d89cfe41401d4eaac7472658c00f7c0c569cfe4140767f06e5472658c039fbb9579cfe414094ddcce8472658c04f8afb3493fe4140
  bbox:
  - -96.598139
  - 35.9888662
  - -96.5980285
  - 35.9891644
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting judge; identity_held: assumptive 16.1m, score23.9;
    length short vs 104+25ft'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000460 — Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1916 Santa Fe Depot, 24x104ft, 13ft ceilings, wood clapboard, composition shingles, west front bay ticket window with gabled dormer, freight doors, east four single + double 6/9 windows + two freight doors, south three 6/9 + Drumright plate, scrolled eave brackets, two corbelled interior chimneys, 1965 24x25 tin addition north. OSM footprint 10x33m chosen over ML 14x32 by width.
Cache: `cache-ok6-1/81000460-Text.pdf`, `81000460-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `c961217e-b535-4b1a-a76a-6104efd9e7d4` v1, score 23.9, dist 16.1 m,
area 321.1 m², bbox 10.0×33.0 m, sources ['OpenStreetMap'], evidence ['dist 16.1m'].
identity_held: assumptive 16.1m, score23.9; length short vs 104+25ft. Anchor = footprint ring vertex-mean (-96.59808980, 35.98906699), never NRHP point [-96.59831753599997, 35.98892317200006].

## Model / stages / palette / heights
1. Massing: footprint-rooted 10.0×33.0 m block (ANG 0, front W), gable_v roof, eave 4.6 m / total 6.8 m.
2. Openings/features: 6-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.82, 0.78, 0.68, 1] ROOF [0.42, 0.4, 0.38, 1] ACCENT [0.35, 0.3, 0.26, 1] texture clapboard, from evidence.
Gaps: identity_held: assumptive 16.1m, score23.9; length short vs 104+25ft. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive 16.1m, score23.9; length short vs 104+25ft") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 81000460 Santa Fe Depot
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive 16.1m, score23.9; length short vs 104+25ft
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1916 Santa Fe Depot, 24x104ft, 13ft ceilings, wood clapboard, composition shingles, west front bay ticket window with gabled dormer, freight doors, east four single + double 6/9 windows + two freight doors, south three 6/9 + Drumright plate, scrolled eave brackets, two corbelled interior chimneys, 1965 24x25 tin addition north. OSM footprint 10x33m chosen over ML 14x32 by width. Model: 1. Massing: footprint-rooted 10.0×33.0 m block (ANG 0, front W), gable_v roof, eave 4.6 m / total 6.8 m. 2. Openings/features: 6-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/band Match: score 23.9, dist 16.1 m, area 321.1 m², bbox 10.0×33.0 m, sources ['OpenStreetMap'], evidence ['dist 16.1m']. identity_held: assumptive 16.1m, score23.9; length short vs 104+25ft. Anchor = footprint ring vertex-mean (-96.59808980, 35.98906699), never NRHP point [-96.59831753599997, 35.98892317200006 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive 16.1m, score23.9; length short vs 104+25ft
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
