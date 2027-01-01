---
nrhp_ref: '82003695'
name: Wells Fargo and Company Livery Stable
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 115 E. Reno Ave.
gers_id: af28b4f1-c1cb-4aa2-8a95-7ab239eba539
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50980159
lat: 35.46465791
eave_height_m: 6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003695.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003695.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003695
sculpt: sculpt.py
anchor:
  lon: -97.50980159
  lat: 35.46465791
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003d1faf51a06058c07e86dcb17dbb414012f6ed24a26058c0fb03e5b67dbb41406c104130a26058c0d253e41071bb4140557b22999f6058c09192681371bb4140ba2c26369f6058c0799b92077dbb414019bcf957a06058c0ae5230197dbb41403d1faf51a06058c07e86dcb17dbb4140
  bbox:
  - -97.5098992
  - 35.464388
  - -97.5097175
  - 35.464774
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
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

# 82003695 — Wells Fargo and Company Livery Stable

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story red-brick Wells Fargo livery/depot 50x140 ft, two-story hayloft front, stepped parapet with enlarged brick dentils/corbelled courses/caps, 16-in walls, large central drive-in entry, smaller door west, casement windows at ends, stall windows filled.

## Match decision

Chosen GERS `af28b4f1-c1cb-4aa2-8a95-7ab239eba539` v1, score 90.0, dist 0.0 m,
area 640.3 m², candidate name None, sources ['OpenStreetMap'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.50980159, 35.46465791), never the NRHP point
(-97.50976877499994, 35.46457621900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×42.7 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 8 side bays, 1 floor(s), rect openings, centred entry.
3. Refinement: documented features (stepped,bigdoor); sign lettering not modelled.

Heights eave 6 m / total 7.6 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): hayloft door in front gable and entry cover; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; cornice/parapet cap band with dentil/bracket course. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003695 Wells Fargo and Company Livery Stable
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story red-brick Wells Fargo livery/depot 50x140 ft, two-story hayloft front, stepped parapet with enlarged brick dentils/corbelled courses/caps, 16-in walls, large central drive-in entry, smaller door west, casement windows at ends, stall windows filled. Model: 1. Massing: footprint-rooted 16.5×42.7 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 5 front bays, 8 side bays, 1 floor(s), rect openings, centred entry. 3. Refinement: documented features (stepped,bigdoor); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 640.3 m², candidate name None, sources ['OpenStreetMap']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.50980159, 35.46465791), never the NRHP point (-97.50976877499994, 35.46457621900004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-story red-brick Wells Fargo livery/depot 50x140 ft, two-story hayloft front, stepped parapet with enlarged brick dentils/corbelled courses/caps, 16-in walls, large central drive-in entry, smaller door west, casement windows at ends, stall windows Stage-5 fix components: hayloft, service, parapet, cornice_dentil (evidence-supported: hayloft, parapet, cornice_dentil; unsupported/generic: service); triangles 444->672, bbox [16.7, 8.9, 42.9]->[16.7, 8.9, 44.3] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: spurious/undocumented service addition penalised in features; centred generic placement does not match documented form/location. Other additions are regular/aligned, no irregular overlapping windows introduced; lettering not modelled.
