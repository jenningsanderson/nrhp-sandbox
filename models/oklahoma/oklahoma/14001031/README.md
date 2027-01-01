---
nrhp_ref: '14001031'
name: Town House Hotel
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 627 Northwest 5th St.
gers_id: 805eccb2-8e71-4970-8076-5a729c749aa8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52403143
lat: 35.47342658
eave_height_m: 13.5
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001031
sculpt: sculpt.py
anchor:
  lon: -97.52403143
  lat: 35.47342658
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007fee1527886158c0c68f8c30a0bc414090c6fc378a6158c0a243e048a0bc4140e3f2695f8a6158c0a11a8a9697bc414060b58d9a8a6158c05f590e9997bc414000ad54ab8a6158c0496b67f393bc4140de52735e886158c01ab9b8d793bc41407fee1527886158c0c68f8c30a0bc4140
  bbox:
  - -97.5240887
  - 35.4732618
  - -97.5239351
  - 35.4736415
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001031 — Town House Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Four-story flat-roof brick Town House Hotel, Art Deco fancy brick vertical emphasis + Spanish Colonial wrought iron/arched door surround on south main elevation only, other sides plain, hung wood multi-light windows south, 1/1 elsewhere, 54 rooms. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/14001031-Text.pdf` + `14001031-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 805eccb2-8e71-4970-8076-5a729c749aa8 v2, score 90.0, dist 0.0m, area 492m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 77.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.52403143, 35.47342658), never the NRHP point
(-97.52404099999995, 35.47343900000004). Model frame u at 88.4°, model 41.7×12.7 m
centred (2.8, -1.7) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 13.5 m / total 14.2 m from nomination
stories/dimensions and photo proportion. Wall [0.6, 0.38, 0.3, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.85, 0.8, 0.72, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("text/photo-only evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14001031 Town House Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Four-story flat-roof brick Town House Hotel, Art Deco fancy brick vertical emphasis + Spanish Colonial wrought iron/arched door surround on south main elevation only, other sides plain, hung wood multi-light windows south, 1/1 elsewhere, 54 rooms. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 805eccb2-8e71-4970-8076-5a729c749aa8 v2, score 90.0, dist 0.0m, area 492m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 77.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.52403143, 35.47342658),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Four-story flat-roof brick Town House Hotel, Art Deco fancy brick vertical emphasis + Spanish Colonial wrought iron/arched door surround on south main elevation only, other sides plain, hung wood multi-light windows south, 1/1 elsewhere, 54 rooms. Photos PDF not digitized; text only. Cache: Stage-5 fix components: arches (evidence-supported: arches; unsupported/generic: none); triangles 1472->1546, bbox [14.2, 13.5, 42.8]->[14.2, 13.5, 42.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
