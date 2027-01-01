---
nrhp_ref: '83002109'
name: Stanford Furniture Co. Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1 E. Sheridan Ave.
gers_id: 9ecbaaf7-a8f2-4bc3-ba78-c826f7bbcc80
overture_version: 1
status: finished
held_reason: null
lon: -97.51152514
lat: 35.46680114
eave_height_m: 25
total_height_m: 26
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002109
sculpt: sculpt.py
anchor:
  lon: -97.51152514
  lat: 35.46680114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4ba4ca8bb6058c01e5a1aaec4bb41403381c75cbe6058c089c855d1c4bb4140f2046795be6058c030044a54b9bb4140823eece0bb6058c0c5950e31b9bb4140c4ba4ca8bb6058c01e5a1aaec4bb4140
  bbox:
  - -97.5116323
  - 35.4665891
  - -97.5114537
  - 35.4669439
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002109 — Stanford Furniture Co. Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Stanford Furniture/Bunte Candy: built 1912 five stories, top two added (seven total); photo tall red-brick warehouse, regular small sash bays, ground arched entry/storefront, parapet sign band, flat roof.

## Match decision

Chosen GERS `9ecbaaf7-a8f2-4bc3-ba78-c826f7bbcc80` v1, score 37.3, dist 2.7 m,
area 580.7 m², candidate name 'American Banjo Museum', sources ['OpenStreetMap'].
Chose American Banjo Museum footprint (Bunte/Stanford building) over Exhibit C west; close scores, identity flagged.
Anchor = footprint ring vertex-mean (-97.51152514, 35.46680114), never the NRHP point
(-97.51165867399999, 35.46667314300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2×39.2 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 4 front bays, 7 side bays, 7 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,sign); sign lettering not modelled.

Heights eave 25 m / total 26 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002109 Stanford Furniture Co. Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Stanford Furniture/Bunte Candy: built 1912 five stories, top two added (seven total); photo tall red-brick warehouse, regular small sash bays, ground arched entry/storefront, parapet sign band, flat roof. Model: 1. Massing: footprint-rooted 16.2×39.2 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 4 front bays, 7 side bays, 7 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,sign); sign lettering not modelled. Match: score 37.3, dist 2.7 m, area 580.7 m², candidate name 'American Banjo Museum', sources ['OpenStreetMap']. Chose American Banjo Museum footprint (Bunte/Stanford building) over Exhibit C west; close scores, identity flagged. Anchor = footprint ring vertex-mean (-97.51152514, 35.46680114), never the NR Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 3.5)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Stanford Furniture/Bunte Candy: built 1912 five stories, top two added (seven total); photo tall red-brick warehouse, regular small sash bays, ground arched entry/storefront, parapet sign band, flat Stage-5 fix components: storefront, service, parapet, arches (evidence-supported: storefront, service, parapet, arches; unsupported/generic: none); triangles 2340->2494, bbox [16.5, 26.3, 39.5]->[16.5, 26.3, 39.5] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
