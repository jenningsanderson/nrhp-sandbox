---
nrhp_ref: '83002106'
name: Rock Island Plow Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 29 E. Reno Ave.
gers_id: 173854ec-5747-4367-828c-36c72d9a5344
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; unjudged stage-3 candidate; Score
  32.3, dist 7.7 m nearest on Reno; identity_held.
lon: -97.51096169
lat: 35.46451931
eave_height_m: 16
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002106
sculpt: sculpt.py
anchor:
  lon: -97.51096169
  lat: 35.46451931
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000075fae6a3b16058c0d22e4be07bbb4140081edfdeb56058c002e1f9fb7bbb4140cd8f64fbb56058c091da1f8370bb4140b625bc4eb46058c00220387870bb4140270fb0fbb36058c043e1b37570bb41406f0c01c0b16058c06128716770bb414075fae6a3b16058c0d22e4be07bbb4140
  bbox:
  - -97.5111073
  - 35.4643678
  - -97.5108423
  - 35.4647212
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; unjudged stage-3 candidate; Score
    32.3, dist 7.7 m nearest on Reno; identity_held.
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002106 — Rock Island Plow Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Four-story red-brick Rock Island Plow warehouse 1909; photo: dark brick corner block, regular industrial sash bays, ground storefront/loading canopy, vertical sign on corner, flat parapet roof.

## Match decision

Chosen GERS `173854ec-5747-4367-828c-36c72d9a5344` v2, score 32.3, dist 7.7 m,
area 906.4 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 32.3, dist 7.7 m nearest on Reno; identity_held.
Anchor = footprint ring vertex-mean (-97.51096169, 35.46451931), never the NRHP point
(-97.51075952799994, 35.46463351500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×39.1 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 8 side bays, 4 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,sign); sign lettering not modelled.

Heights eave 16 m / total 17 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: Score 32.3, dist 7.7 m nearest on Reno; identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002106 Rock Island Plow Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: Score 32.3, dist 7.7 m nearest on Reno; identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Four-story red-brick Rock Island Plow warehouse 1909; photo: dark brick corner block, regular industrial sash bays, ground storefront/loading canopy, vertical sign on corner, flat parapet roof. Model: 1. Massing: footprint-rooted 24.0×39.1 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 5 front bays, 8 side bays, 4 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,sign); sign lettering not modelled. Match: score 32.3, dist 7.7 m, area 906.4 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 32.3, dist 7.7 m nearest on Reno; identity_held. Anchor = footprint ring vertex-mean (-97.51096169, 35.46451931), never the NRHP point (-97.51075952799994, 35.46463351500006). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: Score 32.3, dist 7.7 m nearest on Reno; identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Four-story red-brick Rock Island Plow warehouse 1909; photo: dark brick corner block, regular industrial sash bays, ground storefront/loading canopy, vertical sign on corner, flat parapet Stage-5 fix components: storefront, canopy, service, parapet (evidence-supported: storefront, canopy, service, parapet; unsupported/generic: none); triangles 1656->1930, bbox [24.3, 17.3, 39.4]->[24.3, 17.3, 41.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
