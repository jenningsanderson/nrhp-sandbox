---
nrhp_ref: '76001570'
name: Central High School
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 700 block of N. Robinson
gers_id: 1efc32e6-4bd0-4947-938f-8b88bd2e783b
overture_version: 2
status: finished
held_reason: null
lon: -97.51672755
lat: 35.47554018
eave_height_m: 17.5
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001570
sculpt: sculpt.py
anchor:
  lon: -97.51672755
  lat: 35.47554018
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000003140a209146158c08192a751edbc41404714a463186158c015809076edbc41403bab05f6186158c082c06fe8d2bc4140075f984c156158c08e9c3bb0d2bc41403d02c985146158c094a12aa6d2bc414078a74c7b146158c052c0d1e9d4bc41401ea9bef30b6158c05e6e8b8dd4bc4140ad1e8bc80b6158c0dcfa44f9ddbc4140122cb3ad0b6158c069f1738de0bc4140366156830b6158c06b0025f4e9bc4140b4d9a216146158c052769f88eabc41403140a209146158c08192a751edbc4140
  bbox:
  - -97.5171485
  - 35.4751785
  - -97.5163277
  - 35.4759968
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

# 76001570 — Central High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1910 Central High School, four-story light dressed stone late-Gothic, half-block facing Robinson 7th-8th, crenelated towers framing three street entrances, main entrance full four-cornered tower with cupolas at corners, arched cornice over five fourth-floor tower windows, horizontal lines/overhanging window cornices, statuary niches. Photo viewed.

Cache: `cache-ok7-5/76001570-Text.pdf` + `76001570-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 1efc32e6-4bd0-4947-938f-8b88bd2e783b v2, score 90.0, dist 0.0m, area 5623m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51672755, 35.47554018), never the NRHP point
(-97.51672919499998, 35.47561603100007). Model frame u at 88.0°, model 90.0×71.8 m
centred (4.6, 0.8) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 17.5 m / total 23.0 m from nomination
stories/dimensions and photo proportion. Wall [0.78, 0.72, 0.62, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.45, 0.42, 0.4, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 76001570 Central High School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910 Central High School, four-story light dressed stone late-Gothic, half-block facing Robinson 7th-8th, crenelated towers framing three street entrances, main entrance full four-cornered tower with cupolas at corners, arched cornice over five fourth-floor tower windows, horizontal lines/overhanging window cornices, statuary niches. Photo viewed. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 1efc32e6-4bd0-4947-938f-8b88bd2e783b v2, score 90.0, dist 0.0m, area 5623m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 90.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.51672755, 35.47554018), Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (1 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910 Central High School, four-story light dressed stone late-Gothic, half-block facing Robinson 7th-8th, crenelated towers framing three street entrances, main entrance full four-cornered tower with cupolas at corners, arched cornice over five fourth-floor tower windows, horizontal lines/overhanging window cornices, Stage-5 fix components: tower, arches (evidence-supported: tower, arches; unsupported/generic: none); triangles 4771->4885, bbox [75.9, 23.4, 92.7]->[75.9, 23.4, 92.7] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
