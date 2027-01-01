---
nrhp_ref: '84003322'
name: Patterson, A. W., House
state: oklahoma
county: muskogee
city: Muskogee
address: 1320 W. Okmulgee St.
gers_id: 9ac335db-ebe6-4eed-8a3c-a47c689c6bdf
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point south
  across Okmulgee among south-side houses; chose 360m2 north-side footprint (even
  address 1320)'
lon: -95.38484915
lat: 35.75385143
eave_height_m: 9
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003322
sculpt: sculpt.py
anchor:
  lon: -95.38484915
  lat: 35.75385143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000315aec9ba0d857c0fab5f5d37fe04140d6d70462a3d857c02906483481e0414076cc2f39a4d857c0fcc165ba7ce04140e4912eec9fd857c080924c987ae04140fc04ab459fd857c072d8220e7ee04140b421ffcca0d857c0bfb7e9cf7ee04140315aec9ba0d857c0fab5f5d37fe04140
  bbox:
  - -95.3850234
  - 35.7537413
  - -95.3847212
  - 35.753943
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
    south across Okmulgee among south-side houses; chose 360m2 north-side footprint
    (even address 1320)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003322 — Patterson, A. W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Three-story limestone coursed-ashlar house ~55x85ft full basement, gently pitched red-tile hipped roof large cross gables front/rear, small entry porch, enclosed NW porch, 10x55ft east porch, four 1/1 windows left of entry facade.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `9ac335db-ebe6-4eed-8a3c-a47c689c6bdf` v4, score 2.6, dist 37.4 m,
area 360 m², name None, sources Microsoft ML Buildings.
identity_held: NRHP point south across Okmulgee among south-side houses; chose 360m2 north-side footprint (even address 1320)
Anchor = footprint ring vertex-mean (-95.38484915, 35.75385143), never the NRHP point
(-95.38467392399997, 35.75341079000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.3×25.2 m block on footprint axes (u at 71.2°, front +v),
   hip roof, eave 9 m / total 12.5 m.
2. Openings/features: 5 front / 5 side bays over 3 floor band(s); porch3,chimney1.
3. Refinement: stone wall palette [0.8, 0.76, 0.66, 1], roof [0.62, 0.3, 0.24, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point south across Okmulgee among south-side houses; chose 360m2 north-side footprint (even address 1320)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003322 Patterson, A. W., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point south across Okmulgee among south-side houses; chose 360m2 north-side footprint (even address 1320)
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story limestone coursed-ashlar house ~55x85ft full basement, gently pitched red-tile hipped roof large cross gables front/rear, small entry porch, enclosed NW porch, 10x55ft east porch, four 1/1 windows left of entry facade. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out Model: 1. Massing: footprint-rooted 16.3×25.2 m block on footprint axes (u at 71.2°, front +v), hip roof, eave 9 m / total 12.5 m. 2. Openings/features: 5 front / 5 side bays over 3 floor band(s); porch3,chimney1. 3. Refinement: stone wall palette [0.8, 0.76, 0.66, 1], roof [0.62, 0.3, 0.24, 1], water table, bands; lettering/ Match: score 2.6, dist 37.4 m, area 360 m², name None, sources Microsoft ML Buildings. identity_held: NRHP point south across Okmulgee among south-side houses; chose 360m2 north-side footprint (even address 1320) Anchor = footprint ring vertex-mean (-95.38484915, 35.75385143), never the NRHP point (-95.384 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point south across Okmulgee among south-side houses; chose 360m2 north-side footprint (even address 1320)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story limestone coursed-ashlar house ~55x85ft full basement, gently pitched red-tile hipped roof large cross gables front/rear, small entry porch, enclosed NW porch, 10x55ft east porch, four 1/1 windows left of entry facade. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 1118->1124, bbox [30.8, 13.1, 26.7]->[30.8, 13.1, 26.7] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
