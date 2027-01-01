---
nrhp_ref: '13000943'
name: St. Philip's Episcopal Church
state: oklahoma
county: muskogee
city: Muskogee
address: 502 N. 9th St.
gers_id: e2ff5f07-2b85-4504-a54f-69aaf6f47d0d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest of tight
  cluster 10.4m, footprint smaller than described church; assumptive'
lon: -95.3770853
lat: 35.7574171
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000943
sculpt: sculpt.py
anchor:
  lon: -95.3770853
  lat: 35.7574171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002fad3c3723d857c0dc7cc800f5e04140232d95b723d857c0d1089167f2e0414084f9861d21d857c085718115f1e0414090792e9d20d857c08fe5b8aef3e041402fad3c3723d857c0dc7cc800f5e04140
  bbox:
  - -95.37718
  - 35.7573573
  - -95.3769906
  - 35.7574769
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: nearest
    of tight cluster 10.4m, footprint smaller than described church; assumptive'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000943 — St. Philip's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1931 Tudor Revival church, one story over raised basement, tall pedimented front/rear gables, brick+concrete, metal casement windows, one stained-glass window, brick buttresses, concrete copings/water table/label mouldings, faces west long axis N-S.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `e2ff5f07-2b85-4504-a54f-69aaf6f47d0d` v4, score 29.6, dist 10.4 m,
area 138 m², name None, sources Microsoft ML Buildings.
identity_held: nearest of tight cluster 10.4m, footprint smaller than described church; assumptive
Anchor = footprint ring vertex-mean (-95.37708530, 35.75741710), never the NRHP point
(-95.37728155899998, 35.75744870900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.2×15.0 m block on footprint axes (u at 72.6°, front +v),
   gable_v roof, eave 4.6 m / total 8.2 m.
2. Openings/features: 3 front / 5 side bays over 1 floor band(s); buttress,steps,cross.
3. Refinement: brick wall palette [0.52, 0.28, 0.22, 1], roof [0.3, 0.28, 0.3, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held: nearest of tight cluster 10.4m, footprint smaller than described church; assumptive") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 13000943 St. Philip's Episcopal Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest of tight cluster 10.4m, footprint smaller than described church; assumptive
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1931 Tudor Revival church, one story over raised basement, tall pedimented front/rear gables, brick+concrete, metal casement windows, one stained-glass window, brick buttresses, concrete copings/water table/label mouldings, faces west long axis N-S. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose e Model: 1. Massing: footprint-rooted 9.2×15.0 m block on footprint axes (u at 72.6°, front +v), gable_v roof, eave 4.6 m / total 8.2 m. 2. Openings/features: 3 front / 5 side bays over 1 floor band(s); buttress,steps,cross. 3. Refinement: brick wall palette [0.52, 0.28, 0.22, 1], roof [0.3, 0.28, 0.3, 1], water table, bands; l Match: score 29.6, dist 10.4 m, area 138 m², name None, sources Microsoft ML Buildings. identity_held: nearest of tight cluster 10.4m, footprint smaller than described church; assumptive Anchor = footprint ring vertex-mean (-95.37708530, 35.75741710), never the NRHP point (-95.37728155899998, 35.7574487090 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest of tight cluster 10.4m, footprint smaller than described church; assumptive
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1931 Tudor Revival church, one story over raised basement, tall pedimented front/rear gables, brick+concrete, metal casement windows, one stained-glass window, brick buttresses, concrete copings/water table/label mouldings, faces west long axis N-S. Evidence quality: nomination Text read for all; Photos PDF fetched Stage-5 fix components: pilaster (evidence-supported: pilaster; unsupported/generic: none); triangles 470->476, bbox [18.0, 9.0, 14.2]->[18.0, 9.0, 14.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
