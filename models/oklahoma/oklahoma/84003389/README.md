---
nrhp_ref: '84003389'
name: Pilgrim Congregational Church
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1433 Classen Dr.
gers_id: 3a61ab1a-0ad4-445f-9c49-174292011f5a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52686364
lat: 35.48270374
eave_height_m: 14
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003389
sculpt: sculpt.py
anchor:
  lon: -97.52686364
  lat: 35.48270374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000006cc60ecfb76158c0cb1c812ed0bd4140d051fd39bb6158c042678819d0bd414005db8827bb6158c0d5b551f8c7bd4140f95ae1a7bb6158c082b7f6f4c7bd414029df7d9fbb6158c066964e35c4bd414090fbb1a4b76158c0424aa24dc4bd414084dacaa6b76158c09b8f6b43c5bd41405ba6704eb66158c06b0bcf4bc5bd41407a2178d7b46158c03c873254c5bd414009dc5fe2b46158c0f2dc312bcabd414079043752b66158c08da1f721cabd41401f155a31b76158c01024ef1ccabd4140556d37c1b76158c0bc259419cabd41406cc60ecfb76158c0cb1c812ed0bd4140
  bbox:
  - -97.5270786
  - 35.4825503
  - -97.5266627
  - 35.4829157
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003389 — Pilgrim Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Late Gothic Revival red-brick church, limestone trim; north facade two battlemented towers flanking set-back parapet-gabled bay with large five-unit stone-tracery stained glass, multiple levels/loft/tower levels, wood roof, 1968 three-story education wing side.

## Match decision

Chosen GERS `3a61ab1a-0ad4-445f-9c49-174292011f5a` v3, score 90.0, dist 0.0 m,
area 1053.3 m², candidate name 'City Presbyterian Church,', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.52686364, 35.48270374), never the NRHP point
(-97.52695652299997, 35.48290870300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.7×40.4 m block (u at 0°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 7 side bays, 2 floor(s), gothic openings, centred entry.
3. Refinement: documented features (towers2,steps); sign lettering not modelled.

Heights eave 14 m / total 18.5 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003389 Pilgrim Congregational Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Late Gothic Revival red-brick church, limestone trim; north facade two battlemented towers flanking set-back parapet-gabled bay with large five-unit stone-tracery stained glass, multiple levels/loft/tower levels, wood roof, 1968 three-story education wing side. Model: 1. Massing: footprint-rooted 37.7×40.4 m block (u at 0°, front at +v), roof form per nomination/photo. 2. Openings/features: 5 front bays, 7 side bays, 2 floor(s), gothic openings, centred entry. 3. Refinement: documented features (towers2,steps); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1053.3 m², candidate name 'City Presbyterian Church,', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.52686364, 35.48270374), never the NRHP point (-97.52695652299997, 35.482 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Late Gothic Revival red-brick church, limestone trim; north facade two battlemented towers flanking set-back parapet-gabled bay with large five-unit stone-tracery stained glass, multiple levels/loft/tower levels, wood roof, 1968 three-story education wing Stage-5 fix components: tower, parapet, pilaster, transom_sill (evidence-supported: tower, parapet; unsupported/generic: pilaster, transom_sill); triangles 716->770, bbox [38.5, 18.5, 42.2]->[38.5, 18.5, 42.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
