---
nrhp_ref: '100004176'
name: First Church of Christ, Scientist
state: oklahoma
county: muskogee
city: Muskogee
address: 302 N. 7th St.
gers_id: fdac1dda-12b0-448e-a364-76018a5f3ce5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.37600513
lat: 35.75301867
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004176
sculpt: sculpt.py
anchor:
  lon: -95.37600513
  lat: 35.75301867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f0afd46913d857c09810189062e041404c80ab860ed857c01d716d4d5fe041409a208f850dd857c02cb6494563e0414008b0236912d857c013961d8766e04140f0afd46913d857c09810189062e04140
  bbox:
  - -95.3761849
  - 35.7529084
  - -95.3758253
  - 35.7531289
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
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

# 100004176 — First Church of Christ, Scientist

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1912 Classical Revival restyled Mission Revival 1923, one story 40x82ft, white stucco, shaped pediments, shaped buttresses grade-to-eave, hipped+cross-gabled composition roof, Palladian multi-light windows, raised basement west.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `fdac1dda-12b0-448e-a364-76018a5f3ce5` v4, score 90.0, dist 0.0 m,
area 422 m², name None, sources Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.37600513, 35.75301867), never the NRHP point
(-95.37601499999994, 35.75300900000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×29.0 m block on footprint axes (u at 67.6°, front +v),
   cross roof, eave 5.0 m / total 8.0 m.
2. Openings/features: 5 front / 7 side bays over 1 floor band(s); buttress,band,steps.
3. Refinement: stucco wall palette [0.92, 0.9, 0.84, 1], roof [0.45, 0.38, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004176 First Church of Christ, Scientist
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1912 Classical Revival restyled Mission Revival 1923, one story 40x82ft, white stucco, shaped pediments, shaped buttresses grade-to-eave, hipped+cross-gabled composition roof, Palladian multi-light windows, raised basement west. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out u Model: 1. Massing: footprint-rooted 14.5×29.0 m block on footprint axes (u at 67.6°, front +v), cross roof, eave 5.0 m / total 8.0 m. 2. Openings/features: 5 front / 7 side bays over 1 floor band(s); buttress,band,steps. 3. Refinement: stucco wall palette [0.92, 0.9, 0.84, 1], roof [0.45, 0.38, 0.32, 1], water table, bands; l Match: score 90.0, dist 0.0 m, area 422 m², name None, sources Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.37600513, 35.75301867), never the NRHP point (-95.37601499999994, 35.75300900000008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1912 Classical Revival restyled Mission Revival 1923, one story 40x82ft, white stucco, shaped pediments, shaped buttresses grade-to-eave, hipped+cross-gabled composition roof, Palladian multi-light windows, raised basement west. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo Stage-5 fix components: parapet, pilaster, transom_sill (evidence-supported: parapet, pilaster; unsupported/generic: transom_sill); triangles 720->734, bbox [33.3, 8.0, 25.4]->[33.3, 8.0, 25.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
