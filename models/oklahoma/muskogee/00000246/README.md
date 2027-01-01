---
nrhp_ref: '00000246'
name: United States Post Office and Courthouse
state: oklahoma
county: muskogee
city: Muskogee
address: 111 N. Fifth
gers_id: c6b76321-a655-4d50-97b1-87bcdf3a1a16
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point 92m SW
  of named United States District Court footprint; name+size+height convergence, score
  low'
lon: -95.37440008
lat: 35.75022388
eave_height_m: 15
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000246
sculpt: sculpt.py
anchor:
  lon: -95.37440008
  lat: 35.75022388
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002683ed71f0d757c00bf379200de04140d540f339f7d757c0d38558fd11e04140324e8de1fbd757c088ddd2c501e0414089ac7f21f5d757c0f0445a74fcdf41402683ed71f0d757c00bf379200de04140
  bbox:
  - -95.3747486
  - 35.7498918
  - -95.3740506
  - 35.750549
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
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    92m SW of named United States District Court footprint; name+size+height convergence,
    score low'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000246 — United States Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1915/1938 five-story (appears four) limestone Classical Revival post office/courthouse, full basement, lightwell, low hipped copper roof originally, giant-order colonnade on main front, tall multi-pane windows between columns, smaller upper windows, 1938 rear addition widening sides 32ft. Photos 1-4 viewed.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `c6b76321-a655-4d50-97b1-87bcdf3a1a16` v2, score 17.6, dist 92.1 m,
area 2512 m², name United States District Court, sources OpenStreetMap, Microsoft ML Buildings.
identity_held: NRHP point 92m SW of named United States District Court footprint; name+size+height convergence, score low
Anchor = footprint ring vertex-mean (-95.37440008, 35.75022388), never the NRHP point
(-95.37554618099995, 35.749535077000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 58×66 m block on footprint axes (u at 155.4°, front +v),
   flat roof, eave 15 m / total 17 m.
2. Openings/features: 11 front / 7 side bays over 4 floor band(s); colonnade,steps,band.
3. Refinement: stone wall palette [0.82, 0.78, 0.7, 1], roof [0.45, 0.45, 0.45, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point 92m SW of named United States District Court footprint; name+size+height convergence, score low") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 00000246 United States Post Office and Courthouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point 92m SW of named United States District Court footprint; name+size+height convergence, score low
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1915/1938 five-story (appears four) limestone Classical Revival post office/courthouse, full basement, lightwell, low hipped copper roof originally, giant-order colonnade on main front, tall multi-pane windows between columns, smaller upper windows, 1938 rear addition widening sides 32ft. Photos 1-4 viewed. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed f Model: 1. Massing: footprint-rooted 58×66 m block on footprint axes (u at 155.4°, front +v), flat roof, eave 15 m / total 17 m. 2. Openings/features: 11 front / 7 side bays over 4 floor band(s); colonnade,steps,band. 3. Refinement: stone wall palette [0.82, 0.78, 0.7, 1], roof [0.45, 0.45, 0.45, 1], water table, bands; letter Match: score 17.6, dist 92.1 m, area 2512 m², name United States District Court, sources OpenStreetMap, Microsoft ML Buildings. identity_held: NRHP point 92m SW of named United States District Court footprint; name+size+height convergence, score low Anchor = footprint ring vertex-mean (-95.37440008, 35.750 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point 92m SW of named United States District Court footprint; name+size+height convergence, score low
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1915/1938 five-story (appears four) limestone Classical Revival post office/courthouse, full basement, lightwell, low hipped copper roof originally, giant-order colonnade on main front, tall multi-pane windows between columns, smaller upper windows, 1938 rear addition widening sides 32ft. Photos 1-4 viewed. Evidence Stage-5 fix components: pilaster (evidence-supported: pilaster; unsupported/generic: none); triangles 3444->3450, bbox [80.7, 15.4, 85.1]->[80.7, 15.4, 85.1] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
