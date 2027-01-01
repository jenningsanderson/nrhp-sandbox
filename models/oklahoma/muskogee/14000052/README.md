---
nrhp_ref: '14000052'
name: First Methodist Episcopal Church
state: oklahoma
county: muskogee
city: Muskogee
address: 518 E. Houston St.
gers_id: 0b15bd6a-965f-44a3-8adc-f52508762c05
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point 82m north;
  named Trinity United Methodist Church footprint, text confirms later name; complex
  footprint capped'
lon: -95.35879398
lat: 35.75285244
eave_height_m: 8.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000052
sculpt: sculpt.py
anchor:
  lon: -95.35879398
  lat: 35.75285244
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000002cb6ee8bf0d657c07d09151c5ee041403ccdb85ff4d657c0765a12fb5fe041400ca540b0f4d657c07632384a5ee041407ce7bc6bf5d657c0d6c4a7a55ee04140b8a6e5acf4d657c0df0495a762e04140febc0402f8d657c0d3f47e4864e041406f5e413ff8d657c056d9d2fe62e04140b6ab4665f9d657c0c1d1448e63e041400318e0ccf9d657c04ba71a6261e04140ec6580b0f8d657c0c96cdad660e0414015dff53efad657c0eb19677858e041400a7f2b7ef8d657c098079f9c57e04140da70581af8d657c0aefb7db559e041405e3ea3bef6d657c0a910340b59e04140115fdcfcf5d657c0e807bf1e5de041400cea5be6f4d657c0240c03965ce04140a019c407f6d657c0c216bb7d56e041403716b94cf2d657c0ec3f7caa54e041402cb6ee8bf0d657c07d09151c5ee04140
  bbox:
  - -95.3590238
  - 35.7525838
  - -95.3584318
  - 35.7530604
publishable: false
footprint_problem: complex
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
    82m north; named Trinity United Methodist Church footprint, text confirms later
    name; complex footprint capped'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000052 — First Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Two-and-half-story brick Classical Revival church, full-height eight-column portico, cross-gabled roof, limestone window/door crowns, octagonal cupola, bay window, 50+ stained-glass windows, terra-cotta roof replaced composition. Now Trinity UMC.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `0b15bd6a-965f-44a3-8adc-f52508762c05` v1, score 15.1, dist 81.8 m,
area 1513 m², name Trinity United Methodist Church, sources OpenStreetMap.
identity_held: NRHP point 82m north; named Trinity United Methodist Church footprint, text confirms later name; complex footprint capped
Anchor = footprint ring vertex-mean (-95.35879398, 35.75285244), never the NRHP point
(-95.35854099999995, 35.75374800000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30×42 m block on footprint axes (u at 28.6°, front +v),
   cross roof, eave 8.5 m / total 13.5 m.
2. Openings/features: 5 front / 6 side bays over 2 floor band(s); portico8,cupola,steps.
3. Refinement: brick wall palette [0.5, 0.27, 0.22, 1], roof [0.42, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point 82m north; named Trinity United Methodist Church footprint, text confirms later name; complex footprint capped") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000052 First Methodist Episcopal Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point 82m north; named Trinity United Methodist Church footprint, text confirms later name; complex footprint capped
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-and-half-story brick Classical Revival church, full-height eight-column portico, cross-gabled roof, limestone window/door crowns, octagonal cupola, bay window, 50+ stained-glass windows, terra-cotta roof replaced composition. Now Trinity UMC. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extr Model: 1. Massing: footprint-rooted 30×42 m block on footprint axes (u at 28.6°, front +v), cross roof, eave 8.5 m / total 13.5 m. 2. Openings/features: 5 front / 6 side bays over 2 floor band(s); portico8,cupola,steps. 3. Refinement: brick wall palette [0.5, 0.27, 0.22, 1], roof [0.42, 0.36, 0.32, 1], water table, bands; let Match: score 15.1, dist 81.8 m, area 1513 m², name Trinity United Methodist Church, sources OpenStreetMap. identity_held: NRHP point 82m north; named Trinity United Methodist Church footprint, text confirms later name; complex footprint capped Anchor = footprint ring vertex-mean (-95.35879398, 35.75285244) Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point 82m north; named Trinity United Methodist Church footprint, text confirms later name; complex footprint capped
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Two-and-half-story brick Classical Revival church, full-height eight-column portico, cross-gabled roof, limestone window/door crowns, octagonal cupola, bay window, 50+ stained-glass windows, terra-cotta roof replaced composition. Now Trinity UMC. Evidence quality: nomination Text read for all; Photos PDF fetched Stage-5 fix components: porch_gable, reveals (evidence-supported: porch_gable, reveals; unsupported/generic: none); triangles 1422->1434, bbox [49.1, 15.8, 55.0]->[49.1, 15.8, 55.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
