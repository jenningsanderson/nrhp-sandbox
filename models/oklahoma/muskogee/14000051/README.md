---
nrhp_ref: '14000051'
name: Beth Israel Temple
state: oklahoma
county: muskogee
city: Muskogee
address: 320 S. 9th St.
gers_id: 3d8fcf4e-101a-4d4d-ac91-c6ef22836f64
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.38070905
lat: 35.7487113
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000051
sculpt: sculpt.py
anchor:
  lon: -95.38070905
  lat: 35.7487113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a02413a65ed857c056157541d8df4140ab425e6a5fd857c08701a667d5df4140a760e86c5cd857c0f38fbe49d3df41409c429da85bd857c0c2a38d23d6df4140a02413a65ed857c056157541d8df4140
  bbox:
  - -95.3808237
  - 35.7486355
  - -95.3805944
  - 35.7487871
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

# 14000051 — Beth Israel Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1938 Mission Revival temple, one story, shaped Mission pedimented front/rear gables, brick stuccoed/painted white, arch-topped wood windows, small circular window main elevation, battered buttresses.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `3d8fcf4e-101a-4d4d-ac91-c6ef22836f64` v4, score 90.0, dist 0.0 m,
area 189 m², name None, sources Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.38070905, 35.74871130), never the NRHP point
(-95.38069699999994, 35.748709000000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×17.9 m block on footprint axes (u at 66.4°, front +v),
   gable_v roof, eave 4.4 m / total 7.6 m.
2. Openings/features: 3 front / 5 side bays over 1 floor band(s); buttress,disc,steps.
3. Refinement: stucco wall palette [0.93, 0.91, 0.86, 1], roof [0.5, 0.42, 0.36, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000051 Beth Israel Temple
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1938 Mission Revival temple, one story, shaped Mission pedimented front/rear gables, brick stuccoed/painted white, arch-topped wood windows, small circular window main elevation, battered buttresses. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those model Model: 1. Massing: footprint-rooted 10.5×17.9 m block on footprint axes (u at 66.4°, front +v), gable_v roof, eave 4.4 m / total 7.6 m. 2. Openings/features: 3 front / 5 side bays over 1 floor band(s); buttress,disc,steps. 3. Refinement: stucco wall palette [0.93, 0.91, 0.86, 1], roof [0.5, 0.42, 0.36, 1], water table, bands; Match: score 90.0, dist 0.0 m, area 189 m², name None, sources Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.38070905, 35.74871130), never the NRHP point (-95.38069699999994, 35.748709000000076). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1938 Mission Revival temple, one story, shaped Mission pedimented front/rear gables, brick stuccoed/painted white, arch-topped wood windows, small circular window main elevation, battered buttresses. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early Stage-5 fix components: parapet, pilaster, transom_sill (evidence-supported: parapet, pilaster; unsupported/generic: transom_sill); triangles 482->496, bbox [21.6, 7.6, 17.8]->[21.6, 7.6, 17.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
