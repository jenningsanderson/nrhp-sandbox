---
nrhp_ref: '100005082'
name: Capitol Hill General Hospital
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2400 South Harvey Ave.
gers_id: ae1c6519-ca5d-4928-914e-fe18b9366cf4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51778519
lat: 35.44136416
eave_height_m: 14.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005082
sculpt: sculpt.py
anchor:
  lon: -97.51778519
  lat: 35.44136416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000008a157f25216158c0eeab17e87fb84140b2e77cc2236158c048af61e17fb841407d47e8c2236158c05f7b664980b841403a973d64256158c077bd344580b84140db77fb62256158c0ada81cee7eb84140e72219cd256158c018e945ed7eb84140526342cc256158c0b4999e0b7eb841409ab67f65256158c04859750c7eb841403a973d64256158c04fc0c0bd7cb84140b2e77cc2236158c0377ef2c17cb841407d47e8c2236158c0a84d41237db841402bf63c24216158c04f4af7297db841408a157f25216158c013fefb427eb84140d168bcbe206158c0a8bdd2437eb841403188febf206158c0bfcb56a87fb84140bfb51325216158c02a0c80a77fb841408a157f25216158c0eeab17e87fb84140
  bbox:
  - -97.5179322
  - 35.4413068
  - -97.5176236
  - 35.441415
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

# 100005082 — Capitol Hill General Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: 1930 Art Deco Capitol Hill General Hospital, four stories plus basement, 50-patient capacity and originally 8/1 hung windows. Brick massing, stepped entry and window rhythm are inferred. Mapillary not used.

## Match decision

Chosen GERS `ae1c6519-ca5d-4928-914e-fe18b9366cf4` v2, score 90.0, margin 79.3 over next coordinator candidate, dist 0.0 m, area 258.5 m2, Overture name
null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.51778519, 35.44136416), never the NRHP point
([-97.51777199999998, 35.441388000000074]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized at NPS pdfhost.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.6 x 11.3 m frame at 0.4 degrees
   (footprint fill 0.78), roof/massing form `hospital` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 4-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 14.5 m / total 16.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100005082 Capitol Hill General Hospital
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: 1930 Art Deco Capitol Hill General Hospital, four stories plus basement, 50-patient capacity and originally 8/1 hung windows. Brick massing, stepped entry and window rhythm are inferred. Model: 1. Massing: footprint-rooted 26.6 x 11.3 m frame at 0.4 degrees (footprint fill 0.78), roof/massing form `hospital` from the evidence above. 2. Openings/features: 7-bay principal rhythm and 4-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower Match: score 90.0, margin 79.3 over next coordinator candidate, dist 0.0 m, area 258.5 m2, Overture name null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.51778519, 35.44136416), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: 1930 Art Deco Capitol Hill General Hospital, four stories plus basement, 50-patient capacity and originally 8/1 hung windows. Brick massing, stepped entry and window rhythm are Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: none; unsupported/generic: pilaster, transom_sill, parapet); triangles 1460->1474, bbox [27.1, 16.0, 12.9]->[27.1, 16.0, 12.9] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
