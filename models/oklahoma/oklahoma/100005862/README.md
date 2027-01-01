---
nrhp_ref: '100005862'
name: Brockway Community Center
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1440 North Everest Ave.
gers_id: 1b3e2a4e-0c79-4171-80fc-ca8b781aa691
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.49110955
lat: 35.48356772
eave_height_m: 7.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005862
sculpt: sculpt.py
anchor:
  lon: -97.49110955
  lat: 35.48356772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000b0fc9efd6d5f58c0726da818e7bd4140d45f54f76d5f58c09b705413e9bd4140d3cfe5176f5f58c0beea121fe9bd4140442c071f6f5f58c0ef18c341e7bd4140e53ad7416f5f58c019987043e7bd41400fba84436f5f58c007d15ad1e6bd4140bba4202e6f5f58c0dd51adcfe6bd4140af8339306f5f58c02560cf32e6bd414086ed821c6f5f58c090a0f831e6bd41404a48ff266f5f58c0fd76c883e3bd414086ed821c6f5f58c068b7f182e3bd4140036b8b216f5f58c0151bf33ae2bd4140a4dbb7ff6d5f58c05de15d2ee2bd4140f1bd1afb6d5f58c03e0a325de3bd4140d4a70b676d5f58c02ccd5257e3bd41403fe834666d5f58c0983b8e7ae3bd4140699890c56c5f58c0f13ed873e3bd4140a53d14bb6c5f58c067214b30e6bd4140b08971a36d5f58c0611c5c3ae6bd4140516a2fa26d5f58c06cb07092e6bd414045bc75fe6d5f58c0546ea296e6bd4140b0fc9efd6d5f58c0726da818e7bd4140
  bbox:
  - -97.491166
  - 35.483465
  - -97.4910114
  - 35.4836768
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

# 100005862 — Brockway Community Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: two-story dwelling later Brockway Community Center, purchased in 1968 by the Oklahoma City Federation of Colored Women's Clubs. Roof, porch and materials are inferred from footprint/form. Mapillary not used.

## Match decision

Chosen GERS `1b3e2a4e-0c79-4171-80fc-ca8b781aa691` v2, score 90.0, margin 53.0 over next coordinator candidate, dist 0.0 m, area 215.0 m2, Overture name
null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.49110955, 35.48356772), never the NRHP point
([-97.49103999999994, 35.48357500000003]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4 x 12.3 m frame at 88.6 degrees
   (footprint fill 0.66), roof/massing form `brockway` from the evidence above.
2. Openings/features: 5-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.72, 0.66, 0.55, 1], roof [0.36, 0.34, 0.33, 1], accent [0.88, 0.86, 0.8, 1], texture `clapboard`.
Heights eave 7.5 m / total 9.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100005862 Brockway Community Center
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: two-story dwelling later Brockway Community Center, purchased in 1968 by the Oklahoma City Federation of Colored Women's Clubs. Roof, porch and materials are inferred from footprint/form. Model: 1. Massing: footprint-rooted 20.4 x 12.3 m frame at 88.6 degrees (footprint fill 0.66), roof/massing form `brockway` from the evidence above. 2. Openings/features: 5-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/towe Match: score 90.0, margin 53.0 over next coordinator candidate, dist 0.0 m, area 215.0 m2, Overture name null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.49110955, 35.48356772), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: two-story dwelling later Brockway Community Center, purchased in 1968 by the Oklahoma City Federation of Colored Women's Clubs. Roof, porch and materials are inferred from Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 820->826, bbox [15.3, 10.0, 21.4]->[15.3, 10.0, 21.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
