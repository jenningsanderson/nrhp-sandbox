---
nrhp_ref: '83002097'
name: Avery Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 15 E. California Ave.
gers_id: b1e792bc-3d1d-4682-9357-4c13a3139cdf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.5112286
lat: 35.46564174
eave_height_m: 8.5
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002097
sculpt: sculpt.py
anchor:
  lon: -97.5112286
  lat: 35.46564174
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004938e3eab66058c0e9a4ad0095bb414073897ec8b66058c054162aa4a1bb414018f08d7cb96058c0ada3aa09a2bb4140714ffcbdb96058c0cc5df00e95bb41404938e3eab66058c0e9a4ad0095bb4140
  bbox:
  - -97.5113368
  - 35.4654847
  - -97.5111562
  - 35.4658825
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002097 — Avery Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story red-brick Avery/A&B Instruments, front pilasters into three sections each two double windows, lower siding-filled bays, corbelled diamond brick above, second windows and bays each arched, limestone sills/arch ends/pilaster caps/parapet detail.

## Match decision

Chosen GERS `b1e792bc-3d1d-4682-9357-4c13a3139cdf` v1, score 90.0, dist 0.0 m,
area 661.7 m², candidate name 'Oklahoma Hardware', sources ['OpenStreetMap'].
OSM name on footprint is Oklahoma Hardware, but point/address/2-story form converge on Avery; name rejected.
Anchor = footprint ring vertex-mean (-97.51122860, 35.46564174), never the NRHP point
(-97.51123622499995, 35.465676203000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4×44.0 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 6 front bays, 8 side bays, 2 floor(s), arch openings, centred entry.
3. Refinement: documented features (cornice,sign); sign lettering not modelled.

Heights eave 8.5 m / total 9.3 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002097 Avery Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story red-brick Avery/A&B Instruments, front pilasters into three sections each two double windows, lower siding-filled bays, corbelled diamond brick above, second windows and bays each arched, limestone sills/arch ends/pilaster caps/parapet detail. Model: 1. Massing: footprint-rooted 16.4×44.0 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 6 front bays, 8 side bays, 2 floor(s), arch openings, centred entry. 3. Refinement: documented features (cornice,sign); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 661.7 m², candidate name 'Oklahoma Hardware', sources ['OpenStreetMap']. OSM name on footprint is Oklahoma Hardware, but point/address/2-story form converge on Avery; name rejected. Anchor = footprint ring vertex-mean (-97.51122860, 35.46564174), never the NRHP point (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story red-brick Avery/A&B Instruments, front pilasters into three sections each two double windows, lower siding-filled bays, corbelled diamond brick above, second windows and bays each arched, limestone sills/arch ends/pilaster caps/parapet Stage-5 fix components: parapet, arches, pilaster, transom_sill (evidence-supported: parapet, arches, pilaster, transom_sill; unsupported/generic: none); triangles 1888->1976, bbox [16.7, 9.8, 44.3]->[16.7, 9.8, 44.3] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
