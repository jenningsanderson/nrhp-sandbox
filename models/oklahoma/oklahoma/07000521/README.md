---
nrhp_ref: '07000521'
name: Oklahoma City Municipal Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 200 N. Walker Ave.
gers_id: e4be058c-40f1-464e-a48a-572bf03e40c6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52075182
lat: 35.46894891
eave_height_m: 17.0
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000521
sculpt: sculpt.py
anchor:
  lon: -97.52075182
  lat: 35.46894891
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000023426d65536158c0fe0a3e7210bc41408d62b9a5556158c0573c9a8f10bc41408d62b9a5556158c0b80ec4680cbc414075aa2116566158c08385387b0cbc4140bc87951b566158c042542b5d0bbc4140dafc6431566158c0f79a79cd06bc41402d12c946566158c082621a3c02bc4140332ec14e566158c065f3829900bc4140633f30ec556158c0d6389b8e00bc414081b4ff01566158c0a8ac01a5fcbb4140bd9069c8536158c03134e895fcbb41402f979efa516158c079fa5289fcbb414059164cfc516158c0830c2e6700bc41400c4e8e4c516158c0ac8bdb6800bc4140123c7430516158c01ab9139106bc41400c097316516158c018e9ea330cbc4140598c1590516158c0b2adb02a0cbc4140d0d61c7b516158c02157ea5910bc414023426d65536158c0fe0a3e7210bc4140
  bbox:
  - -97.5208928
  - 35.4686443
  - -97.5205742
  - 35.4692554
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000521 — Oklahoma City Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Four stories on partial basement in buff Bedford limestone, hipped roof, bilateral symmetry, fluted pilasters, ornamental cornice/high parapet, projecting central entry bay with stepped parapet, three entry doors and secondary entrances. Mapillary not used.

## Match decision

Chosen GERS `e4be058c-40f1-464e-a48a-572bf03e40c6` v2, score 90.0, margin 75.6 over next coordinator candidate, dist 0.0 m, area 1714.8 m2, Overture name
"Municipal Building (Oklahoma City City Hall)", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52075182, 35.46894891), never the NRHP point
([-97.52059866499997, 35.46894673000003]). Identity/evidence flags: identity confident; frieze lettering not modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted 65.9 x 27.2 m frame at 88.3 degrees
   (footprint fill 0.92), roof/massing form `municipal` from the evidence above.
2. Openings/features: 11-bay principal rhythm and 4-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.76, 0.68, 0.55, 1], roof [0.42, 0.4, 0.38, 1], accent [0.82, 0.78, 0.68, 1], texture `stone`.
Heights eave 17.0 m / total 20.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 07000521 Oklahoma City Municipal Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Four stories on partial basement in buff Bedford limestone, hipped roof, bilateral symmetry, fluted pilasters, ornamental cornice/high parapet, projecting central entry bay with stepped parapet, three entry doors and secondary entrances. Model: 1. Massing: footprint-rooted 65.9 x 27.2 m frame at 88.3 degrees (footprint fill 0.92), roof/massing form `municipal` from the evidence above. 2. Openings/features: 11-bay principal rhythm and 4-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: score 90.0, margin 75.6 over next coordinator candidate, dist 0.0 m, area 1714.8 m2, Overture name "Municipal Building (Oklahoma City City Hall)", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-me Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Four stories on partial basement in buff Bedford limestone, hipped roof, bilateral symmetry, fluted pilasters, ornamental cornice/high parapet, projecting central entry bay with stepped parapet, three entry doors and secondary Stage-5 fix components: parapet, pilaster (evidence-supported: parapet, pilaster; unsupported/generic: none); triangles 2528->2538, bbox [30.8, 20.0, 67.4]->[30.8, 20.0, 67.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
