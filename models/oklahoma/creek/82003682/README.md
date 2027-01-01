---
nrhp_ref: '82003682'
name: Meacham Building
state: oklahoma
county: creek
city: Oilton
address: 102 E. Main St.
gers_id: 02c4f2b2-6e22-4aaf-8a1b-2c757a961af6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.5855579
lat: 36.08661899
eave_height_m: 10.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003682
sculpt: sculpt.py
anchor:
  lon: -96.5855579
  lat: 36.08661899
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009fe2dd36782558c02d36f7a11c0b4240c139234a7b2558c02703f6871c0b4240804a95287b2558c091200148120b4240503cc2c47a2558c0e51e5c4b120b42409d1e25c07a2558c0740d8eed100b424040958911782558c027423404110b42409fe2dd36782558c02d36f7a11c0b4240
  bbox:
  - -96.58565
  - 36.0864541
  - -96.5854534
  - 36.0868113
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003682 — Meacham Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1916 Meacham Building Oilton, 50x100ft three-story red brick Sullivanesque, front four double windows 3rd, four triple 2nd, double entrance between two large pane-glass 1st, four pilasters, dentils above end 3rd windows, metal awning across 1st front, west concrete-block addition set back 16ft.
Cache: `cache-ok6-1/82003682-Text.pdf`, `82003682-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `02c4f2b2-6e22-4aaf-8a1b-2c757a961af6` v1, score 38.3, dist 1.7 m,
area 651.8 m², bbox 17.7×39.5 m, sources ['OpenStreetMap'], evidence ['dist 1.7m'].
score38.3 dist1.7; footprint includes west addition. Anchor = footprint ring vertex-mean (-96.58555790, 36.08661899), never NRHP point [-96.58557192699999, 36.086825013000066].

## Model / stages / palette / heights
1. Massing: footprint-rooted 17.7×39.5 m block (ANG 0, front S), flat roof, eave 10.6 m / total 11.4 m.
2. Openings/features: 4-bay × 3-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.56, 0.32, 0.26, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.82, 0.78, 0.7, 1] texture brick, from evidence.
Gaps: score38.3 dist1.7; footprint includes west addition. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("front bay rhythm present but side/rear elevations blank; west addition not separated") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 82003682 Meacham Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: front bay rhythm present but side/rear elevations blank; west addition not separated
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1916 Meacham Building Oilton, 50x100ft three-story red brick Sullivanesque, front four double windows 3rd, four triple 2nd, double entrance between two large pane-glass 1st, four pilasters, dentils above end 3rd windows, metal awning across 1st front, west concrete-block addition set back 16ft. Model: 1. Massing: footprint-rooted 17.7×39.5 m block (ANG 0, front S), flat roof, eave 10.6 m / total 11.4 m. 2. Openings/features: 4-bay × 3-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands Match: score 38.3, dist 1.7 m, area 651.8 m², bbox 17.7×39.5 m, sources ['OpenStreetMap'], evidence ['dist 1.7m']. score38.3 dist1.7; footprint includes west addition. Anchor = footprint ring vertex-mean (-96.58555790, 36.08661899), never NRHP point [-96.58557192699999, 36.086825013000066]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: front bay rhythm present but side/rear elevations blank; west addition not separated
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
