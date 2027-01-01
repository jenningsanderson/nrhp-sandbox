---
nrhp_ref: '83002095'
name: Manhattan Building
state: oklahoma
county: muskogee
city: Muskogee
address: 325 W. Broadway
gers_id: 7e102064-6e5a-44ae-964d-577ca4ca6c66
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.37206875
lat: 35.74953108
eave_height_m: 25
total_height_m: 27
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002095
sculpt: sculpt.py
anchor:
  lon: -95.37206875
  lat: 35.74953108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d2b71677cdd757c07dbc4681f4df41409032e202d0d757c05e9d6340f6df4140b8d6cd7bd2d757c03f19e3c3ecdf4140fb5b02f0cfd757c0c978ef03ebdf4140d2b71677cdd757c07dbc4681f4df4140
  bbox:
  - -95.3722219
  - 35.7493596
  - -95.3719156
  - 35.7497025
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

# 83002095 — Manhattan Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1911 eight-story light-gray pressed brick/stone Sullivanesque, ~65x120ft, flat roof+1957 penthouse, two-story base, colossal columns flanking recessed main entry, bands of three 1/1 windows, paired upper windows in vertical bands, dentil second-floor cornice.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `7e102064-6e5a-44ae-964d-577ca4ca6c66` v2, score 52.1, dist 2.3 m,
area 530 m², name Manhattan Apartments, sources OpenStreetMap, Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.37206875, 35.74953108), never the NRHP point
(-95.37200440599997, 35.74942469400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22×36 m block on footprint axes (u at 157.1°, front +v),
   flat roof, eave 25 m / total 27 m.
2. Openings/features: 6 front / 6 side bays over 8 floor band(s); colonnade2,band,canopy,steps.
3. Refinement: brick wall palette [0.78, 0.76, 0.7, 1], roof [0.42, 0.4, 0.38, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): cornice/parapet cap band with dentil/bracket course; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002095 Manhattan Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1911 eight-story light-gray pressed brick/stone Sullivanesque, ~65x120ft, flat roof+1957 penthouse, two-story base, colossal columns flanking recessed main entry, bands of three 1/1 windows, paired upper windows in vertical bands, dentil second-floor cornice. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large sca Model: 1. Massing: footprint-rooted 22×36 m block on footprint axes (u at 157.1°, front +v), flat roof, eave 25 m / total 27 m. 2. Openings/features: 6 front / 6 side bays over 8 floor band(s); colonnade2,band,canopy,steps. 3. Refinement: brick wall palette [0.78, 0.76, 0.7, 1], roof [0.42, 0.4, 0.38, 1], water table, bands;  Match: score 52.1, dist 2.3 m, area 530 m², name Manhattan Apartments, sources OpenStreetMap, Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.37206875, 35.74953108), never the NRHP point (-95.37200440599997, 35.74942469400003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1911 eight-story light-gray pressed brick/stone Sullivanesque, ~65x120ft, flat roof+1957 penthouse, two-story base, colossal columns flanking recessed main entry, bands of three 1/1 windows, paired upper windows in vertical bands, dentil second-floor cornice. Evidence quality: nomination Text read for all; Photos PDF Stage-5 fix components: cornice_dentil, pilaster, transom_sill (evidence-supported: cornice_dentil; unsupported/generic: pilaster, transom_sill); triangles 3720->3924, bbox [34.6, 25.4, 42.3]->[34.6, 25.4, 42.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
