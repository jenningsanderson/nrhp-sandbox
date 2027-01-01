---
nrhp_ref: '13000942'
name: Muskogee Municipal Building
state: oklahoma
county: muskogee
city: Muskogee
address: 229-231 W. Okmulgee Ave.
gers_id: 892ff9c8-329a-465b-ab56-e1077184f212
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point ~176m
  north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination'
lon: -95.37157798
lat: 35.74822162
eave_height_m: 12.8
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000942
sculpt: sculpt.py
anchor:
  lon: -95.37157798
  lat: 35.74822162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a29d2ee6c2d757c05ce3d81fcddf41400a815ce2c8d757c0416150a6d1df4140a9667b99cdd757c044561234c1df414041834d9dc7d757c0f39771aebcdf4140d0fbb5abc6d757c0aaf3a8f8bfdf4140a29d2ee6c2d757c05ce3d81fcddf4140
  bbox:
  - -95.3719238
  - 35.7479456
  - -95.3712707
  - 35.7485855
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
    ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft
    nomination'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000942 — Muskogee Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1930-31 three-story red-brick Municipal Building 120x200ft, ~42ft to parapet, Classical Revival central block with recessed arcade over three entrance doors, restrained Art Deco up-stepped wings, arena west elevation.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `892ff9c8-329a-465b-ab56-e1077184f212` v4, score 15.6, dist 175.6 m,
area 2228 m², name Muskogee City Hall, sources OpenStreetMap, Microsoft ML Buildings.
identity_held: NRHP point ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination
Anchor = footprint ring vertex-mean (-95.37157798, 35.74822162), never the NRHP point
(-95.37184554399994, 35.75016447000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40×62 m block on footprint axes (u at 161.2°, front +v),
   flat roof, eave 12.8 m / total 13.6 m.
2. Openings/features: 9 front / 11 side bays over 3 floor band(s); arcade,steps,band.
3. Refinement: brick wall palette [0.58, 0.3, 0.24, 1], roof [0.42, 0.4, 0.38, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 13000942 Muskogee Municipal Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1930-31 three-story red-brick Municipal Building 120x200ft, ~42ft to parapet, Classical Revival central block with recessed arcade over three entrance doors, restrained Art Deco up-stepped wings, arena west elevation. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared Model: 1. Massing: footprint-rooted 40×62 m block on footprint axes (u at 161.2°, front +v), flat roof, eave 12.8 m / total 13.6 m. 2. Openings/features: 9 front / 11 side bays over 3 floor band(s); arcade,steps,band. 3. Refinement: brick wall palette [0.58, 0.3, 0.24, 1], roof [0.42, 0.4, 0.38, 1], water table, bands; letter Match: score 15.6, dist 175.6 m, area 2228 m², name Muskogee City Hall, sources OpenStreetMap, Microsoft ML Buildings. identity_held: NRHP point ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination Anchor = footprint ring vertex-mean (-95.37157798, 35.74822162), never th Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1930-31 three-story red-brick Municipal Building 120x200ft, ~42ft to parapet, Classical Revival central block with recessed arcade over three entrance doors, restrained Art Deco up-stepped wings, arena west elevation. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets Stage-5 fix components: parapet (evidence-supported: parapet; unsupported/generic: none); triangles 2656->2660, bbox [58.2, 13.2, 71.9]->[58.2, 13.2, 71.9] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
