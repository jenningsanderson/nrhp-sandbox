---
nrhp_ref: '84003170'
name: Murphy, George A., House
state: oklahoma
county: muskogee
city: Muskogee
address: 1321 W. Okmulgee St.
gers_id: 9914fdc0-ca6b-490b-81a1-497761768376
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 12.1m, area208
  matches 45x50ft exactly'
lon: -95.3849934
lat: 35.7531489
eave_height_m: 9
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003170
sculpt: sculpt.py
anchor:
  lon: -95.3849934
  lat: 35.7531489
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b4fc2f1a1d857c0a74fbc1468e04140a6da029da4d857c059ac3cdc69e04140e7c6f484a5d857c00d350a4966e04140dc3bb4d9a2d857c05bd8898164e041409b4fc2f1a1d857c0a74fbc1468e04140
  bbox:
  - -95.3851025
  - 35.7530672
  - -95.3848843
  - 35.7532306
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
    12.1m, area208 matches 45x50ft exactly'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003170 — Murphy, George A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Three-story light-stucco house ~45x50ft red-tile hipped roof, one-story 15x60ft porch across front, SW/east porches, NW carport, front hipped dormer, central stucco chimney, large fixed windows sidelights flanking door, blind/open arcades west.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `9914fdc0-ca6b-490b-81a1-497761768376` v4, score 27.9, dist 12.1 m,
area 208 m², name None, sources Microsoft ML Buildings.
identity_held: nearest 12.1m, area208 matches 45x50ft exactly
Anchor = footprint ring vertex-mean (-95.38499340, 35.75314890), never the NRHP point
(-95.38494752999998, 35.75331522400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.1×15.9 m block on footprint axes (u at 67.6°, front +v),
   hip roof, eave 9 m / total 12 m.
2. Openings/features: 4 front / 4 side bays over 3 floor band(s); porch_full,dormer,chimney1.
3. Refinement: stucco wall palette [0.88, 0.84, 0.74, 1], roof [0.62, 0.3, 0.24, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 12.1m, area208 matches 45x50ft exactly") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003170 Murphy, George A., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 12.1m, area208 matches 45x50ft exactly
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story light-stucco house ~45x50ft red-tile hipped roof, one-story 15x60ft porch across front, SW/east porches, NW carport, front hipped dormer, central stucco chimney, large fixed windows sidelights flanking door, blind/open arcades west. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extrac Model: 1. Massing: footprint-rooted 13.1×15.9 m block on footprint axes (u at 67.6°, front +v), hip roof, eave 9 m / total 12 m. 2. Openings/features: 4 front / 4 side bays over 3 floor band(s); porch_full,dormer,chimney1. 3. Refinement: stucco wall palette [0.88, 0.84, 0.74, 1], roof [0.62, 0.3, 0.24, 1], water table, bands; Match: score 27.9, dist 12.1 m, area 208 m², name None, sources Microsoft ML Buildings. identity_held: nearest 12.1m, area208 matches 45x50ft exactly Anchor = footprint ring vertex-mean (-95.38499340, 35.75314890), never the NRHP point (-95.38494752999998, 35.75331522400006). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 12.1m, area208 matches 45x50ft exactly
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story light-stucco house ~45x50ft red-tile hipped roof, one-story 15x60ft porch across front, SW/east porches, NW carport, front hipped dormer, central stucco chimney, large fixed windows sidelights flanking door, blind/open arcades west. Evidence quality: nomination Text read for all; Photos PDF fetched Stage-5 fix components: porch_gable, dormer (evidence-supported: porch_gable, dormer; unsupported/generic: none); triangles 1224->1246, bbox [22.9, 12.6, 20.1]->[22.9, 12.6, 20.1] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
