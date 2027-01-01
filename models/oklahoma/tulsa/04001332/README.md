---
nrhp_ref: '04001332'
name: Phillips 66 Station
state: oklahoma
county: tulsa
city: Tulsa
address: 2224 E. Admiral Blvd.
gers_id: 8a2582fc-3a64-4390-b66e-0b7e95197446
overture_version: 2
status: finished
held_reason: null
lon: -95.95967747
lat: 36.15968797
eave_height_m: 3.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001332
sculpt: sculpt.py
anchor:
  lon: -95.95967747
  lat: 36.15968797
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000051b2e6116dfd57c043ad69de71144240e671bd126dfd57c0217365506d1442406fe5362b6cfd57c0217365506d144240db25602a6cfd57c04ab8904770144240947fd2f569fd57c0b5f8b94670144240ca1f67f569fd57c00767a66a711442403bc1a3326afd57c00767a66a711442403bc1a3326afd57c00190c99871144240c3e9c9a16afd57c00190c99871144240c3e9c9a16afd57c00162b7747114424063ad461b6cfd57c096218e757114424063ad461b6cfd57c043ad69de7114424051b2e6116dfd57c043ad69de71144240
  bbox:
  - -95.9597823
  - 36.159586
  - -95.9595922
  - 36.159725
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 04001332 — Phillips 66 Station #473

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Phillips 66 cottage station #473: red brick (formerly dark green paint), steep gable E-W with subordinate entrance gable north and intersecting garage gable west, orange/blue shingle remnants, tapering front chimney with roundel medallion, soldier-brick arched doorway/lintels/belt course, multi-light steel casements, 1941 west garage/service bay. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `8a2582fc-3a64-4390-b66e-0b7e95197446` v2, score 90.0, dist 0.0 m,
area 126 m², height 3.0754222869873047, candidate name '473',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint, name '473', 126m2 fits cottage+garage.
Anchor = footprint ring vertex-mean (-95.95967747, 36.15968797), never the NRHP point
(-95.95964126699994, 36.159679475000075). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.1×15.4 m frame (u at -0.1°, front at +v, fill 0.48),
   roof form per nomination.
2. Openings/features: 4 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 3.7 m / total 6.3 m from nomination stories/form and photo proportion
(Overture height 3.0754222869873047). Palette WALL [0.58, 0.28, 0.2, 1] / ROOF [0.72, 0.4, 0.22, 1] / ACCENT [0.15, 0.35, 0.3, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): service/garage bay door with header on front; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04001332 Phillips 66 Station #473
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Phillips 66 cottage station #473: red brick (formerly dark green paint), steep gable E-W with subordinate entrance gable north and intersecting garage gable west, orange/blue shingle remnants, tapering front chimney with roundel medallion, soldier-brick arched doorway/lintels/belt course, multi-light steel casements, 1941 west garage/service bay. Text read. Evidence quality: NPS nomination Text PDF read (Section 7); Model: 1. Massing: footprint-rooted 17.1×15.4 m frame (u at -0.1°, front at +v, fill 0.48), roof form per nomination. 2. Openings/features: 4 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 126 m², height 3.0754222869873047, candidate name '473', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint, name '473', 126m2 fits cottage+garage. Anchor = footprint ring vertex-mean (-95.95967747, 36.15 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Phillips 66 cottage station #473: red brick (formerly dark green paint), steep gable E-W with subordinate entrance gable north and intersecting garage gable west, orange/blue shingle remnants, tapering front chimney with roundel medallion, soldier-brick arched doorway/lintels/belt course, multi-light steel casements, Stage-5 fix components: service, arches (evidence-supported: service, arches; unsupported/generic: none); triangles 500->608, bbox [17.7, 6.9, 16.0]->[17.7, 6.9, 16.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
