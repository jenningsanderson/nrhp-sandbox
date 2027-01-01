---
nrhp_ref: '78002254'
name: Union Depot
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 300 7th St., SW
gers_id: 127ed0a4-1c05-4258-be91-afb0cb9a2850
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51862591
lat: 35.45739129
eave_height_m: 13.5
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002254
sculpt: sculpt.py
anchor:
  lon: -97.51862591
  lat: 35.45739129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000028000000e4897b87366158c090a1630795ba414084acb882376158c090a1630795ba4140e4cbfa83376158c033d9e49590ba4140f756c96c356158c0095a379490ba4140c1b6346d356158c0e06af8718fba414015fd46e0346158c04bab21718fba4140df5cb2e0346158c0ed1eea888dba4140fc581c29366158c082dec0898dba41405b785e2a366158c078cce5ab89ba4140f79e80dc346158c0e30c0fab89ba41402c3f15dc346158c01215aa9b8bba4140bc75feed326158c0e895fc998bba41401c9540ef326158c0325aa20e86ba41409085e810386158c01b18d41286ba414066063b0f386158c03b4ca02d8cba4140fad0aa3b3b6158c0fa8a24308cba4140826f9a3e3b6158c029eca2e881ba4140942d37bd306158c058703fe081ba414029ed0dbe306158c09b2386787fba41400046860b2f6158c00664af777fba41406b86af0a2f6158c0647a1dcc81ba414021d96d61276158c0523d3ec681ba4140993a7e5e276158c0b2f2cb608cba4140de67a6c52a6158c0713150638cba414008e753c72a6158c068c988b086ba414008e753c72a6158c00f0ef62686ba4140e288ff852f6158c0620c512a86ba41408269bd842f6158c05424157c89ba41403737a6272c6158c096e5907989ba4140d81764262c6158c00bc2cbc28dba4140d154f42c2d6158c0a081a2c38dba41403c951d2c2d6158c0bca882f68fba414024f48eae2d6158c0bca882f68fba41405a9423ae2d6158c03307f7b990ba41404f65074b2b6158c074c872b790ba4140f045c5492b6158c0efd7ae1a95ba4140a249bd022c6158c08497851b95ba4140d8e951022c6158c0a7f79edb95ba4140e4897b87366158c0787302e495ba4140e4897b87366158c090a1630795ba4140
  bbox:
  - -97.519241
  - 35.457015
  - -97.5180279
  - 35.4576993
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002254 — Union Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1930-31 Union Depot, stone Spanish-influenced station, arched portico+tower, 70x70ft main lobby vaulted 20ft, 50000sqft, 11000sqft baggage wing, rock garden. Overture name 'Union Station'.

Cache: `cache-ok7-5/78002254-Text.pdf` + `78002254-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 127ed0a4-1c05-4258-be91-afb0cb9a2850 v2, score 104.6, dist 0.0m, area 4930m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.58 'Union Station'"], margin 104.6 over next candidate. awaiting judge; complex footprint modelled as prism
Anchor = footprint ring vertex-mean (-97.51862591, 35.45739129), never the NRHP point
(-97.51860650699996, 35.45738212100008). Model frame u at -0.1°, model 109.9×75.6 m
centred (-0.7, -3.8) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 13.5 m / total 26.0 m from nomination
stories/dimensions and photo proportion. Wall [0.8, 0.76, 0.68, 1], roof
[0.58, 0.36, 0.28, 1], accent [0.45, 0.42, 0.4, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented porch/portico: paired columns, flat porch roof and entablature band at central entry; sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: complex footprint modelled as prism") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002254 Union Depot
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: footprint complex: complex footprint modelled as prism
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1930-31 Union Depot, stone Spanish-influenced station, arched portico+tower, 70x70ft main lobby vaulted 20ft, 50000sqft, 11000sqft baggage wing, rock garden. Overture name 'Union Station'. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 127ed0a4-1c05-4258-be91-afb0cb9a2850 v2, score 104.6, dist 0.0m, area 4930m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.58 'Union Station'"], margin 104.6 over next candidate. awaiting judge; complex footprint modelled a Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex: complex footprint modelled as prism
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1930-31 Union Depot, stone Spanish-influenced station, arched portico+tower, 70x70ft main lobby vaulted 20ft, 50000sqft, 11000sqft baggage wing, rock garden. Overture name 'Union Station'. Cache: `cache-ok7-5/78002254-Text.pdf` + `78002254-Photos.pdf` (sequential fetch, no 429). Mapillary not used. 1930-31 Union Stage-5 fix components: tower, porch, arch, reveals (evidence-supported: tower, porch, arch, reveals; unsupported/generic: none); triangles 3063->3269, bbox [110.3, 26.2, 79.6]->[110.3, 26.2, 79.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
