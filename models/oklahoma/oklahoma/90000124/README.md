---
nrhp_ref: '90000124'
name: Oklahoma Historical Society Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2100 Lincoln Blvd.
gers_id: 3412006d-ce5f-4424-9eac-76a7dc689725
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50170232
lat: 35.490172
eave_height_m: 16
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000124
sculpt: sculpt.py
anchor:
  lon: -97.50170232
  lat: 35.490172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000230000006b3bb71a236058c0b901fad8b8be414053f9e81e236058c0449550b0b5be4140cd8646c11d6058c0f69be4a2b5be41401a69a9bc1d6058c07297b32db9be4140aab0636d1d6058c04818062cb9be4140507f07501d6058c0b3582f2bb9be41407afeb4511d6058c0fbae08feb7be4140c2572a5e1b6058c019f6c5efb7be414035eb3136196058c072f90fe9b7be41407798405b186058c0dd674b0cb8be41407da0cb8a176058c0d7ec9282b8be4140ad3e0dce166058c06cc0d65bb9be414060764f1e166058c01e650e93babe41408a6bc6b3156058c0293ba2e7bbbe414025027a86156058c03a162532bdbe41404e812788156058c045bea662bebe414007d2c5a6156058c0eb5800aebfbe4140726e13ee156058c0808868cfc0be4140adb4d661166058c0de0033dfc1be4140b39f200c176058c0c600e4dfc2be4140cac749bc176058c0ef37da71c3be41407ce24a87186058c08481e7dec3be41404c5b1256196058c084aff902c4be4140b61f3a4e1b6058c0d7ad5406c4be4140aa6b48371d6058c07eaa0a0dc4be414092297a3b1d6058c019ff3ee3c2be41403e59315c1d6058c0aebe15e4c2be4140ebb6faa01d6058c0437eece4c2be4140867bc0971d6058c0ac3cdc69c6be414077459506236058c017ab178dc6be4140ca43f009236058c037fe4465c3be4140fa3aba5b236058c0ccbd1b66c3be414083d9a95e236058c0ce177b2fbebe4140f435cb65236058c0b901fad8b8be41406b3bb71a236058c0b901fad8b8be4140
  bbox:
  - -97.5021605
  - 35.4899181
  - -97.5013138
  - 35.4904343
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000124 — Oklahoma Historical Society Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story granite/limestone neoclassical Wiley Post Historical Building 1929-30, elevated 6 ft, front ten tapered two-story Ionic columns under entablature with square end columns, OKLAHOMA HISTORICAL SOCIETY inscription/wreaths, egg-and-dart, granite base/steps.

## Match decision

Chosen GERS `3412006d-ce5f-4424-9eac-76a7dc689725` v3, score 104.2, dist 0.0 m,
area 3394.8 m², candidate name 'Oklahoma Judicial Center', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.50170232, 35.49017200), never the NRHP point
(-97.50213277799998, 35.49008650500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 57.1×76.7 m block (u at 90°, front at +v), roof form per nomination/photo.
2. Openings/features: 10 front bays, 7 side bays, 3 floor(s), rect openings, centred entry.
3. Refinement: documented features (columns,cornice,steps,baseband); sign lettering not modelled.

Heights eave 16 m / total 17.6 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 90000124 Oklahoma Historical Society Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story granite/limestone neoclassical Wiley Post Historical Building 1929-30, elevated 6 ft, front ten tapered two-story Ionic columns under entablature with square end columns, OKLAHOMA HISTORICAL SOCIETY inscription/wreaths, egg-and-dart, granite base/steps. Model: 1. Massing: footprint-rooted 57.1×76.7 m block (u at 90°, front at +v), roof form per nomination/photo. 2. Openings/features: 10 front bays, 7 side bays, 3 floor(s), rect openings, centred entry. 3. Refinement: documented features (columns,cornice,steps,baseband); sign lettering not modelled. Match: score 104.2, dist 0.0 m, area 3394.8 m², candidate name 'Oklahoma Judicial Center', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.50170232, 35.49017200), never the NRHP point (-97.50213277799998, 35.490 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story granite/limestone neoclassical Wiley Post Historical Building 1929-30, elevated 6 ft, front ten tapered two-story Ionic columns under entablature with square end columns, OKLAHOMA HISTORICAL SOCIETY inscription/wreaths, egg-and-dart, granite Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: none; unsupported/generic: pilaster, transom_sill, parapet); triangles 2588->2602, bbox [78.3, 17.6, 57.3]->[78.3, 17.6, 57.3] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
