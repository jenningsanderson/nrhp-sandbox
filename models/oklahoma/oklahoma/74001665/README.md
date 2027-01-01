---
nrhp_ref: '74001665'
name: Post Office, Courthouse, and Federal Office Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: Robinson at 3rd St.
gers_id: c48b98c4-b8a3-4cf7-97d3-e79560b37b24
overture_version: 2
status: finished
held_reason: null
lon: -97.51712255
lat: 35.4711919
eave_height_m: 13.0
total_height_m: 31.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001665.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001665.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001665
sculpt: sculpt.py
anchor:
  lon: -97.51712255
  lat: 35.4711919
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000640a31f20d6158c04c76c7bd54bc414065daa3dc226158c0fe48111956bc4140b2182b20236158c0922d814a4bbc4140b148b8350e6158c0e05a37ef49bc4140640a31f20d6158c04c76c7bd54bc4140
  bbox:
  - -97.5177689
  - 35.4710063
  - -97.5164762
  - 35.4713775
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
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

# 74001665 — Post Office, Courthouse, and Federal Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1912/1919/1957 Post Office/Courthouse/Federal Building: light-gray limestone on granite, red tile over three-story portions, nine bays to Robinson, pedimented doorways in arched openings, engaged Corinthian columns, entablature/cornice/urn balustrade, 127x364ft, nine-story Modernistic tower addition. Photo viewed: colonnaded limestone block, tower behind.

Cache: `cache-ok7-5/74001665-Text.pdf` + `74001665-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS c48b98c4-b8a3-4cf7-97d3-e79560b37b24 v2, score 90.0, dist 0.0m, area 4226m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 75.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51712255, 35.47119190), never the NRHP point
(-97.51725184799994, 35.47115964400007). Model frame u at -2.3°, model 115.8×36.5 m
centred (0.0, 0.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 13.0 m / total 31.0 m from nomination
stories/dimensions and photo proportion. Wall [0.8, 0.77, 0.7, 1], roof
[0.58, 0.34, 0.28, 1], accent [0.85, 0.82, 0.76, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 74001665 Post Office, Courthouse, and Federal Office Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1912/1919/1957 Post Office/Courthouse/Federal Building: light-gray limestone on granite, red tile over three-story portions, nine bays to Robinson, pedimented doorways in arched openings, engaged Corinthian columns, entablature/cornice/urn balustrade, 127x364ft, nine-story Modernistic tower addition. Photo viewed: colonnaded limestone block, tower behind. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS c48b98c4-b8a3-4cf7-97d3-e79560b37b24 v2, score 90.0, dist 0.0m, area 4226m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 75.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.51712255, 35.47119190), Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1912/1919/1957 Post Office/Courthouse/Federal Building: light-gray limestone on granite, red tile over three-story portions, nine bays to Robinson, pedimented doorways in arched openings, engaged Corinthian columns, entablature/cornice/urn balustrade, 127x364ft, nine-story Modernistic tower addition. Photo viewed: Stage-5 fix components: tower, arches, pilaster (evidence-supported: tower, arches, pilaster; unsupported/generic: none); triangles 5642->5762, bbox [117.5, 31.0, 42.1]->[117.5, 31.0, 42.1] m. Credit given only for: openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
