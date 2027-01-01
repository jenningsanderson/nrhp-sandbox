---
nrhp_ref: '100002544'
name: Thomas, Reverend L.W., Homestead
state: oklahoma
county: muskogee
city: Summit
address: 5805 Oktaha Rd.
gers_id: 1c01a981-6296-4813-ba58-e5be6fb5b094
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.4177556
lat: 35.67331195
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002544
sculpt: sculpt.py
anchor:
  lon: -95.4177556
  lat: 35.67331195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d4056113beda57c078f2e9b12dd6414029cb10c7bada57c072f3322f2cd64140361da622bada57c0ff59f3e32fd64140b149230bbdda57c00b30873831d641405ea7ec4fbdda57c0a0f595ac2fd641408db5bfb3bdda57c0055fe2d92fd64140d4056113beda57c078f2e9b12dd64140
  bbox:
  - -95.4178513
  - 35.6732234
  - -95.4176108
  - 35.6733771
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002544 — Thomas, Reverend L.W., Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1922 two-story Craftsman house, wood clapboard/stucco/concrete, full-width stucco porch with gable-front porch roof on three stucco columns, decorative brackets/cross timbers, brick exterior chimney, five 6/6 windows upstairs front, one-story gable wing west. Homestead complex, main house only.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `1c01a981-6296-4813-ba58-e5be6fb5b094` v4, score 67.4, dist 2.6 m,
area 234 m², name None, sources Microsoft ML Buildings.
complex: homestead five buildings, main house modelled
Anchor = footprint ring vertex-mean (-95.41775560, 35.67331195), never the NRHP point
(-95.41787857827394, 35.673278216373966).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.1×18.9 m block on footprint axes (u at 74.6°, front +v),
   gable_u roof, eave 6.4 m / total 9.0 m.
2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_full,chimney1,dormer.
3. Refinement: wood wall palette [0.85, 0.8, 0.68, 1], roof [0.35, 0.3, 0.28, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: complex: homestead five buildings, main house modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100002544 Thomas, Reverend L.W., Homestead
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: complex: homestead five buildings, main house modelled
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1922 two-story Craftsman house, wood clapboard/stucco/concrete, full-width stucco porch with gable-front porch roof on three stucco columns, decorative brackets/cross timbers, brick exterior chimney, five 6/6 windows upstairs front, one-story gable wing west. Homestead complex, main house only. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs Model: 1. Massing: footprint-rooted 13.1×18.9 m block on footprint axes (u at 74.6°, front +v), gable_u roof, eave 6.4 m / total 9.0 m. 2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_full,chimney1,dormer. 3. Refinement: wood wall palette [0.85, 0.8, 0.68, 1], roof [0.35, 0.3, 0.28, 1], water table, ba Match: score 67.4, dist 2.6 m, area 234 m², name None, sources Microsoft ML Buildings. complex: homestead five buildings, main house modelled Anchor = footprint ring vertex-mean (-95.41775560, 35.67331195), never the NRHP point (-95.41787857827394, 35.673278216373966). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: complex: homestead five buildings, main house modelled
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1922 two-story Craftsman house, wood clapboard/stucco/concrete, full-width stucco porch with gable-front porch roof on three stucco columns, decorative brackets/cross timbers, brick exterior chimney, five 6/6 windows upstairs front, one-story gable wing west. Homestead complex, main house only. Evidence quality: Stage-5 fix components: porch_gable, cornice_dentil, reveals (evidence-supported: porch_gable, cornice_dentil, reveals; unsupported/generic: none); triangles 1072->1194, bbox [24.9, 9.6, 19.2]->[24.9, 9.6, 19.2] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
