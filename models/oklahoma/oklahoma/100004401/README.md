---
nrhp_ref: '100004401'
name: Trinity United Presbyterian Church
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2301 NE 23rd St.
gers_id: 3633a956-3c43-4ff6-9a95-291b30ab14c0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.47061419
lat: 35.49345257
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004401
sculpt: sculpt.py
anchor:
  lon: -97.47061419
  lat: 35.49345257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000a32f73701f5e58c0e89326ef2dbf41400c337e2b235e58c04ea14ed42dbf41406536c824235e58c0fc94be6b2bbf4140008860c1225e58c04f93196f2bbf4140ad8905be225e58c0d97c5c1b2abf41404f31186d1f5e58c04af086342abf4140fc32bd691f5e58c09246600729bf4140eab0c22d1f5e58c0bbc50d0929bf414055f1eb2c1f5e58c01b7222b028bf41400ee9013d1e5e58c0562eafb728bf41406e08443e1e5e58c01bfc581c29bf4140625d26d41d5e58c06efab31f29bf41403ee367c81d5e58c04c4ae6fd24bf41406893c3271d5e58c03508180225bf41403e1416261d5e58c02f1dce5724bf41407b8e23311c5e58c0d619845e24bf4140a40dd1321c5e58c0cfccddf824bf414033f9669b1b5e58c0b78a0ffd24bf4140577325a71b5e58c0f7afac3429bf4140f2f2cf671b5e58c0202f5a3629bf41409f0b7e761b5e58c0adbdf49b2ebf414014d7e7201e5e58c04d87a9882ebf4140f778211d1e5e58c07207a0072dbf41401a91836d1f5e58c00dcc65fe2cbf4140a32f73701f5e58c0e89326ef2dbf4140
  bbox:
  - -97.4708966
  - 35.4932966
  - -97.4704227
  - 35.4936099
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004401 — Trinity United Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

1945 cross-T gabled sanctuary in mottled red brick, eaves about 14 ft and ridge about 28 ft, light-gray composition shingles, front portico with four white square posts, white steeple box/short tower and Celtic cross, 6/6 white windows, round louvered gable vent, plus flat-roof education/fellowship additions. Mapillary not used.

## Match decision

Chosen GERS `3633a956-3c43-4ff6-9a95-291b30ab14c0` v2, score 112.1, margin 95.4 over next coordinator candidate, dist 0.0 m, area 804.0 m2, Overture name
"Trinity Presbyterian Church", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.47061419, 35.49345257), never the NRHP point
([-97.47052999999994, 35.49346200000008]). Identity/evidence flags: identity confident; complex additions simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.1 x 27.5 m frame at 1.0 degrees
   (footprint fill 0.55), roof/massing form `trinity` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.58, 0.32, 0.26, 1], roof [0.62, 0.62, 0.6, 1], accent [0.88, 0.86, 0.8, 1], texture `brick`.
Heights eave 8.5 m / total 10.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004401 Trinity United Presbyterian Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1945 cross-T gabled sanctuary in mottled red brick, eaves about 14 ft and ridge about 28 ft, light-gray composition shingles, front portico with four white square posts, white steeple box/short tower and Celtic cross, 6/6 white windows, round louvered gable vent, plus flat-roof education/fellowship additions. Model: 1. Massing: footprint-rooted 34.1 x 27.5 m frame at 1.0 degrees (footprint fill 0.55), roof/massing form `trinity` from the evidence above. 2. Openings/features: 7-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower/ Match: score 112.1, margin 95.4 over next coordinator candidate, dist 0.0 m, area 804.0 m2, Overture name "Trinity Presbyterian Church", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.47061419, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1945 cross-T gabled sanctuary in mottled red brick, eaves about 14 ft and ridge about 28 ft, light-gray composition shingles, front portico with four white square posts, white steeple box/short tower and Celtic cross, 6/6 white windows, round louvered gable vent, plus flat-roof education/fellowship Stage-5 fix components: tower, porch_gable, reveals (evidence-supported: tower, porch_gable, reveals; unsupported/generic: none); triangles 688->740, bbox [34.7, 15.9, 30.6]->[34.7, 15.9, 30.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
