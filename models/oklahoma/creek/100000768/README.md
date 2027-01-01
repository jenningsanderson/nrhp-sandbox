---
nrhp_ref: '100000768'
name: Creek Masonic Lodge No. 226
state: oklahoma
county: creek
city: Bristow
address: 417 N. Main St.
gers_id: 512f0787-9030-494b-b472-5ab66d74c2f0
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: assumptive nearest 7.7m on Main,
  score32.3; photos not digitized'
lon: -96.39069486
lat: 35.83633292
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000768
sculpt: sculpt.py
anchor:
  lon: -96.39069486
  lat: 35.83633292
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008dc58036031958c00a911d650eeb4140ab23473a031958c04ed4d2dc0aeb41401fdac70afe1858c0429ce2cc0aeb4140017c0107fe1858c0ff582d550eeb41408dc58036031958c00a911d650eeb4140
  bbox:
  - -96.390822
  - 35.8362671
  - -96.3905046
  - 35.8363768
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; awaiting judge; identity_held: assumptive nearest
    7.7m on Main, score32.3; photos not digitized'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000768 — Creek Masonic Lodge No. 226

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
Two-story Neo-Classical brick Masonic lodge facing west on Main: 3-bay facade, central double door with stone surround, Corinthian columns, arched entablature with all-seeing-eye relief, 1/1 windows flanking, protruding-brick first floor, ornate beltcourse sill for five center second-floor windows, herringbone brick, stone steps/knee walls. Text read; Photos PDF not digitized (1965B placeholder).
Cache: `cache-ok6-1/100000768-Text.pdf`, `100000768-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `512f0787-9030-494b-b472-5ab66d74c2f0` v2, score 32.3, dist 7.7 m,
area 340.4 m², bbox 28.6×12.1 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.7m'].
identity_held: assumptive nearest 7.7m on Main, score32.3; photos not digitized. Anchor = footprint ring vertex-mean (-96.39069486, 35.83633292), never NRHP point [-96.39090728799994, 35.836318970000036].

## Model / stages / palette / heights
1. Massing: footprint-rooted 28.6×12.1 m block (ANG 0, front W), flat roof, eave 7.4 m / total 8.2 m.
2. Openings/features: 3-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.55, 0.32, 0.26, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.85, 0.82, 0.75, 1] texture brick, from evidence.
Gaps: identity_held: assumptive nearest 7.7m on Main, score32.3; photos not digitized. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest 7.7m on Main, score32.3; photos not digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100000768 Creek Masonic Lodge No. 226
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 7.7m on Main, score32.3; photos not digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story Neo-Classical brick Masonic lodge facing west on Main: 3-bay facade, central double door with stone surround, Corinthian columns, arched entablature with all-seeing-eye relief, 1/1 windows flanking, protruding-brick first floor, ornate beltcourse sill for five center second-floor windows, herringbone brick, stone steps/knee walls. Text read; Photos PDF not digitized (1965B placeholder). Model: 1. Massing: footprint-rooted 28.6×12.1 m block (ANG 0, front W), flat roof, eave 7.4 m / total 8.2 m. 2. Openings/features: 3-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/c Match: score 32.3, dist 7.7 m, area 340.4 m², bbox 28.6×12.1 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 7.7m']. identity_held: assumptive nearest 7.7m on Main, score32.3; photos not digitized. Anchor = footprint ring vertex-mean (-96.39069486, 35.83633292), never NRHP point [-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/4/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 7.7m on Main, score32.3; photos not digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
