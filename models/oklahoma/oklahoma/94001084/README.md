---
nrhp_ref: '94001084'
name: Edwards, Walter J. and Frances W., House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1621 N.E. Grand Blvd.
gers_id: a1b18ac5-ef07-4368-8647-6c87b4e6b4d0
overture_version: 2
status: finished
held_reason: null
lon: -97.46577914
lat: 35.48567048
eave_height_m: 7
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001084
sculpt: sculpt.py
anchor:
  lon: -97.46577914
  lat: 35.48567048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000037c2a222ce5d58c0d2e7fe452bbe41406d623722ce5d58c055ac753d2cbe41406688be16cf5d58c07e2b233f2cbe414031e82917cf5d58c0259ea2d92bbe4140896f7209d15d58c0e4dc26dc2bbe414054cfdd09d15d58c0f60599092bbe41400c37853ad15d58c0268a35012bbe41400c37853ad15d58c0618e79782abe414018135102d15d58c0618e79782abe4140add22703d15d58c05c339ead28be41409ce337e0ce5d58c09ef419ab28be41406743a3e0ce5d58c04b6c883b28be41404f04711ece5d58c021edda3928be414085a4051ece5d58c0ebd3e06c29be4140435953b4cd5d58c0ebd3e06c29be4140af997cb3cd5d58c0d2e7fe452bbe414037c2a222ce5d58c0d2e7fe452bbe4140
  bbox:
  - -97.4658953
  - 35.4856026
  - -97.46568
  - 35.4857253
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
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

# 94001084 — Edwards, Walter J. and Frances W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Tudor Revival brick house, complex steep roof: central clipped gable curving to SE eave, smaller projecting gables, south cutaway balcony with tall external chimney, shed/hipped sections, hipped dormer, tall end-wall chimneys, one-story front-gable foyer/entry bay, small hipped kitchen porch.

## Match decision

Chosen GERS `a1b18ac5-ef07-4368-8647-6c87b4e6b4d0` v2, score 35.5, dist 4.5 m,
area 201.8 m², candidate name None, sources ['Esri Community Maps', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.46577914, 35.48567048), never the NRHP point
(-97.46583717899995, 35.48575400800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.6×19.5 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 5 side bays, 2 floor(s), rect openings, centred entry.
3. Refinement: documented features (chimney,dormer,porch); sign lettering not modelled.

Heights eave 7 m / total 10.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; dormer/gable window on front. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 94001084 Edwards, Walter J. and Frances W., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Tudor Revival brick house, complex steep roof: central clipped gable curving to SE eave, smaller projecting gables, south cutaway balcony with tall external chimney, shed/hipped sections, hipped dormer, tall end-wall chimneys, one-story front-gable foyer/entry bay, small hipped kitchen porch. Model: 1. Massing: footprint-rooted 13.6×19.5 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 5 front bays, 5 side bays, 2 floor(s), rect openings, centred entry. 3. Refinement: documented features (chimney,dormer,porch); sign lettering not modelled. Match: score 35.5, dist 4.5 m, area 201.8 m², candidate name None, sources ['Esri Community Maps', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.46577914, 35.48567048), never the NRHP point (-97.46583717899995, 35.48575400800007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/4/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 3.5)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Tudor Revival brick house, complex steep roof: central clipped gable curving to SE eave, smaller projecting gables, south cutaway balcony with tall external chimney, shed/hipped sections, hipped dormer, tall end-wall chimneys, one-story front-gable foyer/entry bay, small hipped kitchen Stage-5 fix components: porch_gable, balcony, dormer (evidence-supported: porch_gable, balcony, dormer; unsupported/generic: none); triangles 804->892, bbox [21.9, 11.7, 14.4]->[22.2, 11.7, 14.4] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
