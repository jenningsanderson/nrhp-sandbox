---
nrhp_ref: '100005863'
name: McClean House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 141 NE 26th St.
gers_id: e43df2be-a265-4472-9eab-00f50b29520e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50797818
lat: 35.49707582
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005863
sculpt: sculpt.py
anchor:
  lon: -97.50797818
  lat: 35.49707582
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e19b0189816058c07806b243a1bf4140dbad1ba5816058c07806b243a1bf414047ee44a4816058c05a01744ea2bf414063fe1bc5836058c042bfa552a2bf4140c31d5ec6836058c09cf639e3a0bf4140f2cf0ce2836058c031b610e4a0bf41401c4fbae3836058c0855e7f129fbf4140409b66cb836058c0855e7f129fbf41400afbd1cb836058c0a363bd079ebf41409aec9fa7816058c0bba58b039ebf41403bcd5da6816058c02be56b859fbf414041bb438a816058c0972595849fbf4140e19b0189816058c07806b243a1bf4140
  bbox:
  - -97.5080499
  - 35.4970097
  - -97.5079062
  - 35.4971412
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

# 100005863 — McClean House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: 1911 Prairie School adaptation, one-story wrap-around porch across south facade and half the east side, flat porch roof on brick columns, brick piers with cast-stone caps, blond-brick upper stories with corner quoins and red-brick above-grade basement. Mapillary not used.

## Match decision

Chosen GERS `e43df2be-a265-4472-9eab-00f50b29520e` v2, score 90.0, margin 67.7 over next coordinator candidate, dist 0.0 m, area 178.0 m2, Overture name
null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.50797818, 35.49707582), never the NRHP point
([-97.50799099999995, 35.497070000000065]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.2 x 12.7 m frame at 89.7 degrees
   (footprint fill 0.95), roof/massing form `mcclean` from the evidence above.
2. Openings/features: 5-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.76, 0.64, 0.46, 1], roof [0.38, 0.36, 0.34, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 8.5 m / total 10.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100005863 McClean House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: 1911 Prairie School adaptation, one-story wrap-around porch across south facade and half the east side, flat porch roof on brick columns, brick piers with cast-stone caps, blond-brick upper stories with corner quoins and red-brick above-grade basement. Model: 1. Massing: footprint-rooted 14.2 x 12.7 m frame at 89.7 degrees (footprint fill 0.95), roof/massing form `mcclean` from the evidence above. 2. Openings/features: 5-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower Match: score 90.0, margin 67.7 over next coordinator candidate, dist 0.0 m, area 178.0 m2, Overture name null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.50797818, 35.49707582), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: 1911 Prairie School adaptation, one-story wrap-around porch across south facade and half the east side, flat porch roof on brick columns, brick piers with cast-stone caps, blond-brick upper stories with corner quoins and red-brick above-grade Stage-5 fix components: porch_gable, pilaster (evidence-supported: porch_gable, pilaster; unsupported/generic: none); triangles 778->790, bbox [15.7, 10.5, 16.9]->[15.7, 10.5, 16.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
