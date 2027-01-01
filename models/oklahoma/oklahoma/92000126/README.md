---
nrhp_ref: '92000126'
name: Oklahoma County Courthouse
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 321 Park Ave.
gers_id: 30dbd77e-58b8-4487-896e-b1e76f1c3381
overture_version: 1
status: finished
held_reason: null
lon: -97.51870276
lat: 35.46922871
eave_height_m: 48
total_height_m: 50
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000126
sculpt: sculpt.py
anchor:
  lon: -97.51870276
  lat: 35.46922871
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000002c0bcb44366158c03e92376513bc414078712c39386158c0c647307a13bc41404e4ea37f386158c0d25c024b09bc4140a3c8ff89366158c0c0f1102109bc4140fccb4983366158c02a74b91c0abc4140acd161742f6158c0a290aee309bc41404db21f732f6158c0b48b0eed08bc414078adce7b2d6158c06d697fb108bc4140d787f5462d6158c003249a4011bc414036a737482d6158c0c1a49d3f12bc4140cb660e492d6158c0561cbdd012bc4140590119952f6158c0ea09a6f512bc4140f4c5de8b2f6158c072439d0315bc414081b971e6326158c0f5f3a62215bc4140850e153e366158c025a6553e15bc41402c0bcb44366158c03e92376513bc4140
  bbox:
  - -97.5190734
  - 35.4690153
  - -97.5183885
  - 35.4693983
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000126 — Oklahoma County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Thirteen-story Indiana limestone Art Deco courthouse 1936-37, 203x132 ft base rising three stories then stepped-back 173x89 ft shaft ten more, granite wing walls/monumental steps, carved bands/dentils/medallions/inscriptions, vertical fenestration bands between limestone pilasters, embellished entrances.

## Match decision

Chosen GERS `30dbd77e-58b8-4487-896e-b1e76f1c3381` v1, score 25.0, dist 158.5 m,
area 2200.2 m², candidate name 'Oklahoma County Courthouse', sources ['OpenStreetMap'].
Rejected point-in Municipal Building/City Hall footprint (NRHP point wrong); chose named Oklahoma County Courthouse footprint 158.5 m east.
Anchor = footprint ring vertex-mean (-97.51870276, 35.46922871), never the NRHP point
(-97.52081902999998, 35.46894942900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 62.1×42.3 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 9 front bays, 7 side bays, 13 floor(s), rect openings, centred entry.
3. Refinement: documented features (stepped,baseband,steps,sign); sign lettering not modelled.

Heights eave 48 m / total 50 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 92000126 Oklahoma County Courthouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Thirteen-story Indiana limestone Art Deco courthouse 1936-37, 203x132 ft base rising three stories then stepped-back 173x89 ft shaft ten more, granite wing walls/monumental steps, carved bands/dentils/medallions/inscriptions, vertical fenestration bands between limestone pilasters, embellished entrances. Model: 1. Massing: footprint-rooted 62.1×42.3 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 9 front bays, 7 side bays, 13 floor(s), rect openings, centred entry. 3. Refinement: documented features (stepped,baseband,steps,sign); sign lettering not modelled. Match: score 25.0, dist 158.5 m, area 2200.2 m², candidate name 'Oklahoma County Courthouse', sources ['OpenStreetMap']. Rejected point-in Municipal Building/City Hall footprint (NRHP point wrong); chose named Oklahoma County Courthouse footprint 158.5 m east. Anchor = footprint ring vertex-mean (-97.51870 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (21 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Thirteen-story Indiana limestone Art Deco courthouse 1936-37, 203x132 ft base rising three stories then stepped-back 173x89 ft shaft ten more, granite wing walls/monumental steps, carved bands/dentils/medallions/inscriptions, vertical fenestration bands between limestone pilasters, embellished Stage-5 fix components: pilaster (evidence-supported: pilaster; unsupported/generic: none); triangles 5664->5670, bbox [62.3, 50.0, 43.9]->[62.3, 50.0, 43.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
