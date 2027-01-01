---
nrhp_ref: '100004740'
name: State Highway Department Testing Laboratory
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2311 North Central Ave.
gers_id: bdc4df4b-5b55-426c-95e8-1a8f1e5eddc2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50771787
lat: 35.49289574
eave_height_m: 10.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004740
sculpt: sculpt.py
anchor:
  lon: -97.50771787
  lat: 35.49289574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d2110a5b7d6058c0ff61a64819bf4140f2875572846058c0c9d81a5b19bf4140da458776846058c04e25034015bf4140f55db6427d6058c0efeeb72c15bf41407efca5457d6058c06873412212bf4140095f4ebf7a6058c0c1768b1b12bf41400f643db57a6058c00932022a1cbf414049731a587d6058c0b02eb8301cbf4140d2110a5b7d6058c0ff61a64819bf4140
  bbox:
  - -97.5080849
  - 35.4927401
  - -97.5074895
  - 35.4930478
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004740 — State Highway Department Testing Laboratory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS evidence; NPS Text PDF oversized/not retrieved and Photos placeholder)

Substitute evidence only: 1934 Art Deco State Highway Department Testing Laboratory, later Oklahoma Veterans Memorial Building, with 1949/1950 additions. Stepped parapet and vertical institutional bays are inferred from style/footprint, not read from the nomination. Mapillary not used.

## Match decision

Chosen GERS `bdc4df4b-5b55-426c-95e8-1a8f1e5eddc2` v2, score 90.0, margin 86.1 over next coordinator candidate, dist 0.0 m, area 1031.9 m2, Overture name
"State of Oklahoma", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.50771787, 35.49289574), never the NRHP point
([-97.50764599999997, 35.49289500000003]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination Text PDF oversized/not retrieved, Photos placeholder.

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.7 x 27.5 m frame at 179.6 degrees
   (footprint fill 0.57), roof/massing form `highwaylab` from the evidence above.
2. Openings/features: 11-bay principal rhythm and 3-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.76, 0.68, 0.55, 1], roof [0.42, 0.4, 0.38, 1], accent [0.2, 0.22, 0.25, 1], texture `stone`.
Heights eave 10.5 m / total 12.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("footprint too-big per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004740 State Highway Department Testing Laboratory
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence only: 1934 Art Deco State Highway Department Testing Laboratory, later Oklahoma Veterans Memorial Building, with 1949/1950 additions. Stepped parapet and vertical institutional bays are inferred from style/footprint, not read from the nomination. Model: 1. Massing: footprint-rooted 43.7 x 27.5 m frame at 179.6 degrees (footprint fill 0.57), roof/massing form `highwaylab` from the evidence above. 2. Openings/features: 11-bay principal rhythm and 3-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/ Match: score 90.0, margin 86.1 over next coordinator candidate, dist 0.0 m, area 1031.9 m2, Overture name "State of Oklahoma", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.50771787, 35.492895 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-big
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence only: 1934 Art Deco State Highway Department Testing Laboratory, later Oklahoma Veterans Memorial Building, with 1949/1950 additions. Stepped parapet and vertical institutional bays are inferred from style/footprint, not read from the Stage-5 fix components: parapet (evidence-supported: parapet; unsupported/generic: none); triangles 2064->2068, bbox [44.2, 12.0, 29.0]->[44.2, 12.0, 29.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
