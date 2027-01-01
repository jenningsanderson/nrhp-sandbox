---
nrhp_ref: '85002829'
name: Post Blacksmith Shop
state: oklahoma
county: muskogee
city: Fort Gibson
address: 905 Garrison Ave.
gers_id: acccd6bc-2ffc-4187-954a-8b844c92b1c4
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: chose 112m2 matching
  22x60ft over 232m2 adjutant footprint'
lon: -95.25430945
lat: 35.80906592
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002829
sculpt: sculpt.py
anchor:
  lon: -95.25430945
  lat: 35.80906592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d68d774746d057c0fdbfeac891e74140e17a14ae47d057c0fdd98f1491e7414053dad1ee46d057c0a6ce48298de7414048ed348845d057c011f5ccdc8de74140d68d774746d057c0fdbfeac891e74140
  bbox:
  - -95.254375
  - 35.8089954
  - -95.2542439
  - 35.8091365
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: chose 112m2
    matching 22x60ft over 232m2 adjutant footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002829 — Post Blacksmith Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1867 one-story stone blacksmith shop, 20x40ft enlarged 22x60ft by 1872, later wood addition, two large opposing door openings + smaller end pedestrian opening, 3-5 windows in 22in stone walls, two interior chimneys through pitched roof equidistant from ends.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `acccd6bc-2ffc-4187-954a-8b844c92b1c4` v1, score 19.4, dist 20.6 m,
area 112 m², name None, sources OpenStreetMap.
identity_held: chose 112m2 matching 22x60ft over 232m2 adjutant footprint
Anchor = footprint ring vertex-mean (-95.25430945, 35.80906592), never the NRHP point
(-95.25404183199998, 35.80911434500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.1×13.9 m block on footprint axes (u at 17.2°, front +v),
   gable_u roof, eave 3.8 m / total 6.2 m.
2. Openings/features: 4 front / 2 side bays over 1 floor band(s); chimney2,arch_entry.
3. Refinement: stone wall palette [0.72, 0.64, 0.52, 1], roof [0.42, 0.38, 0.34, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): service/garage bay door with header on front. Addresses judge's largest discrepancy ("identity/footprint held: chose 112m2 matching 22x60ft over 232m2 adjutant footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 85002829 Post Blacksmith Shop
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: chose 112m2 matching 22x60ft over 232m2 adjutant footprint
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1867 one-story stone blacksmith shop, 20x40ft enlarged 22x60ft by 1872, later wood addition, two large opposing door openings + smaller end pedestrian opening, 3-5 windows in 22in stone walls, two interior chimneys through pitched roof equidistant from ends. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scan Model: 1. Massing: footprint-rooted 8.1×13.9 m block on footprint axes (u at 17.2°, front +v), gable_u roof, eave 3.8 m / total 6.2 m. 2. Openings/features: 4 front / 2 side bays over 1 floor band(s); chimney2,arch_entry. 3. Refinement: stone wall palette [0.72, 0.64, 0.52, 1], roof [0.42, 0.38, 0.34, 1], water table, bands;  Match: score 19.4, dist 20.6 m, area 112 m², name None, sources OpenStreetMap. identity_held: chose 112m2 matching 22x60ft over 232m2 adjutant footprint Anchor = footprint ring vertex-mean (-95.25430945, 35.80906592), never the NRHP point (-95.25404183199998, 35.80911434500007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: chose 112m2 matching 22x60ft over 232m2 adjutant footprint
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1867 one-story stone blacksmith shop, 20x40ft enlarged 22x60ft by 1872, later wood addition, two large opposing door openings + smaller end pedestrian opening, 3-5 windows in 22in stone walls, two interior chimneys through pitched roof equidistant from ends. Evidence quality: nomination Text read for all; Photos PDF Stage-5 fix components: service (evidence-supported: service; unsupported/generic: none); triangles 350->384, bbox [12.8, 6.8, 16.6]->[12.8, 6.8, 16.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
