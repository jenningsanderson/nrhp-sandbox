---
nrhp_ref: '79002009'
name: Mid-Continent Life Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1400 Classen Dr.
gers_id: 546dcdcc-9896-4620-a625-2577cf618f0c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52597375
lat: 35.48334847
eave_height_m: 16.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002009
sculpt: sculpt.py
anchor:
  lon: -97.52597375
  lat: 35.48334847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008918c0a5ad6158c0fc427eece4bd41408f4bc1bfad6158c056b950f9d7bd4140704edb75a56158c0860fdbccd7bd41406a1bda5ba56158c0c158dfc0e4bd41408918c0a5ad6158c0fc427eece4bd4140
  bbox:
  - -97.5262298
  - 35.4831482
  - -97.5257177
  - 35.4835487
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002009 — Mid-Continent Life Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1927 Mid-Continent Life Building, four-story classical white limestone, faces south, 150ft E-W x 70ft deep, formal balustraded entrance portico on four massive Corinthian columns spanning 2nd-3rd levels, three broad stone step flights, bronze doors, two penthouses.

Cache: `cache-ok7-5/79002009-Text.pdf` + `79002009-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 546dcdcc-9896-4620-a625-2577cf618f0c v2, score 90.0, dist 0.0m, area 2004m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 73.9 over next candidate. awaiting judge; footprint depth double nomination (merged rear), modelled 24m-deep front block
Anchor = footprint ring vertex-mean (-97.52597375, 35.48334847), never the NRHP point
(-97.52606684999995, 35.48333962300006). Model frame u at -0.7°, model 45.9×24.0 m
centred (-0.0, 0.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 16.5 m / total 19.0 m from nomination
stories/dimensions and photo proportion. Wall [0.84, 0.81, 0.74, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.7, 0.64, 0.54, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged: footprint depth double nomination (merged rear), modelled 24m-deep front block") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002009 Mid-Continent Life Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint merged: footprint depth double nomination (merged rear), modelled 24m-deep front block
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1927 Mid-Continent Life Building, four-story classical white limestone, faces south, 150ft E-W x 70ft deep, formal balustraded entrance portico on four massive Corinthian columns spanning 2nd-3rd levels, three broad stone step flights, bronze doors, two penthouses. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 546dcdcc-9896-4620-a625-2577cf618f0c v2, score 90.0, dist 0.0m, area 2004m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 73.9 over next candidate. awaiting judge; footprint depth double nomination (merged rear), modelled 24m-d Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint merged: footprint depth double nomination (merged rear), modelled 24m-deep front block
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1927 Mid-Continent Life Building, four-story classical white limestone, faces south, 150ft E-W x 70ft deep, formal balustraded entrance portico on four massive Corinthian columns spanning 2nd-3rd levels, three broad stone step flights, bronze doors, two penthouses. Cache: `cache-ok7-5/79002009-Text.pdf` + Stage-5 fix components: porch_gable, reveals (evidence-supported: porch_gable, reveals; unsupported/generic: none); triangles 3296->3308, bbox [46.4, 18.6, 28.5]->[46.4, 18.6, 30.4] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
