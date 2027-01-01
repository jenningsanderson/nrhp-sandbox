---
nrhp_ref: '100004400'
name: Oklahoma City Schools Administration Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 400 N. Walnut Ave.
gers_id: 74d63ec9-ccda-42fe-b380-79a02c79af5a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50833962
lat: 35.47091525
eave_height_m: 10.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004400
sculpt: sculpt.py
anchor:
  lon: -97.50833962
  lat: 35.47091525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008f64a07c8b6058c04f571c7343bc4140134f2ca6886058c0fb2aaf4b43bc4140379bd88d886058c0178ed60748bc414091813cbb7c6058c076dec66647bc414097862bb17c6058c0c960206349bc41409b6e7e688b6058c0bc3c9d2b4abc4140832cb06c8b6058c06325e65949bc41406f6d97ec8e6058c087cdb68949bc4140ab402d068f6058c054cc9c8944bc4140dc4603788b6058c09c64f55844bc41408f64a07c8b6058c04f571c7343bc4140
  bbox:
  - -97.5087295
  - 35.4708037
  - -97.5076106
  - 35.4710135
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

# 100004400 — Oklahoma City Schools Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Classical Revival red-brick administration building: 1919 one floor plus basement and 1928 east addition of two floors plus basement, west pediment with cast-stone cap/wreath, recessed portico with round Georgian and square end columns, cast-stone belt/parapet caps, quoins, basket-weave band and 6/6 windows. Mapillary not used.

## Match decision

Chosen GERS `74d63ec9-ccda-42fe-b380-79a02c79af5a` v1, score 90.0, margin 65.7 over next coordinator candidate, dist 0.0 m, area 1128.1 m2, Overture name
null, sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.50833962, 35.47091525), never the NRHP point
([-97.50855199999995, 35.47091500000005]). Identity/evidence flags: identity confident; long footprint includes link/addition.

## Model / stages / palette / heights

1. Massing: footprint-rooted 76.5 x 17.2 m frame at 178.1 degrees
   (footprint fill 0.49), roof/massing form `admin` from the evidence above.
2. Openings/features: 15-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 10.5 m / total 12.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004400 Oklahoma City Schools Administration Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Classical Revival red-brick administration building: 1919 one floor plus basement and 1928 east addition of two floors plus basement, west pediment with cast-stone cap/wreath, recessed portico with round Georgian and square end columns, cast-stone belt/parapet caps, quoins, basket-weave band and 6/6 windows. Model: 1. Massing: footprint-rooted 76.5 x 17.2 m frame at 178.1 degrees (footprint fill 0.49), roof/massing form `admin` from the evidence above. 2. Openings/features: 15-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower Match: score 90.0, margin 65.7 over next coordinator candidate, dist 0.0 m, area 1128.1 m2, Overture name null, sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.50833962, 35.47091525), never the NRHP point ([-97.508551999 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Classical Revival red-brick administration building: 1919 one floor plus basement and 1928 east addition of two floors plus basement, west pediment with cast-stone cap/wreath, recessed portico with round Georgian and square end columns, cast-stone belt/parapet caps, quoins, basket-weave band and 6/6 Stage-5 fix components: porch_gable, parapet, pilaster (evidence-supported: porch_gable, parapet, pilaster; unsupported/generic: none); triangles 1838->1854, bbox [77.8, 10.5, 21.8]->[77.8, 10.8, 21.8] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
