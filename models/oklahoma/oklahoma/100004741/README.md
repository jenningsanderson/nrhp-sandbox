---
nrhp_ref: '100004741'
name: Iroquois Apartments
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 900 NW 13th St.
gers_id: 00b397dd-33aa-438f-8fe9-75153e1f8833
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52734625
lat: 35.4820161
eave_height_m: 8.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004741
sculpt: sculpt.py
anchor:
  lon: -97.52734625
  lat: 35.4820161
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000027d30db9be6158c08a69f008b8bd414062e2ea5bc16158c08a69f008b8bd414062e2ea5bc16158c0b33b495fadbd414027d30db9be6158c0b33b495fadbd414027d30db9be6158c08a69f008b8bd4140
  bbox:
  - -97.5274267
  - 35.4818534
  - -97.5272658
  - 35.4821788
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004741 — Iroquois Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Two-story painted-brick Tudor Revival apartments, steeply pitched cross-gabled composition roof, exposed rafter tails, large central front gable and smaller side gables, triple 1/1 windows under smaller gables, centered entrance with brick pilasters/cast-stone arch and arched gable window. Mapillary not used.

## Match decision

Chosen GERS `00b397dd-33aa-438f-8fe9-75153e1f8833` v2, score 90.0, margin 72.2 over next coordinator candidate, dist 0.0 m, area 524.6 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52734625, 35.48201610), never the NRHP point
([-97.52736699999997, 35.482046000000025]). Identity/evidence flags: identity confident.

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.3 x 14.3 m frame at 90.0 degrees
   (footprint fill 1.00), roof/massing form `iroquois` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.62, 0.44, 0.36, 1], roof [0.34, 0.32, 0.32, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 8.0 m / total 12.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004741 Iroquois Apartments
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story painted-brick Tudor Revival apartments, steeply pitched cross-gabled composition roof, exposed rafter tails, large central front gable and smaller side gables, triple 1/1 windows under smaller gables, centered entrance with brick pilasters/cast-stone arch and arched gable window. Model: 1. Massing: footprint-rooted 35.3 x 14.3 m frame at 90.0 degrees (footprint fill 1.00), roof/massing form `iroquois` from the evidence above. 2. Openings/features: 7-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/towe Match: score 90.0, margin 72.2 over next coordinator candidate, dist 0.0 m, area 524.6 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.52734625, 35.48201610), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story painted-brick Tudor Revival apartments, steeply pitched cross-gabled composition roof, exposed rafter tails, large central front gable and smaller side gables, triple 1/1 windows under smaller gables, centered entrance with brick pilasters/cast-stone arch and arched gable Stage-5 fix components: arches, pilaster, transom_sill, parapet (evidence-supported: arches, pilaster; unsupported/generic: transom_sill, parapet); triangles 1040->1128, bbox [15.8, 12.9, 36.0]->[15.8, 12.9, 36.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
