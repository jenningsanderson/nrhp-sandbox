---
nrhp_ref: '84003159'
name: Coss, V. R., House
state: oklahoma
county: muskogee
city: Muskogee
address: 1315 W. Okmulgee St.
gers_id: 07de4535-4f12-4c2e-8155-84c97d545f1c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 6.1m assumptive,
  score33.9'
lon: -95.38464027
lat: 35.75304277
eave_height_m: 9
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003159
sculpt: sculpt.py
anchor:
  lon: -95.38464027
  lat: 35.75304277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ce5e6c109cd857c0d913138a63e04140f7d7e19e9dd857c06de7566364e041408c69a67b9dd857c073d2a00d65e041407fe3c6889fd857c0de825b2d66e041409622f94aa0d857c09e15078662e04140e56f8cae9cd857c09f91088d60e04140ce5e6c109cd857c0d913138a63e04140
  bbox:
  - -95.3847835
  - 35.7529465
  - -95.3845254
  - 35.7531182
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
    6.1m assumptive, score33.9'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003159 — Coss, V. R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Three-story red-brick house ~50x75ft red-tile hipped roof, two large one-story square porches front/west, two-story enclosed rear porch, east projecting wing leaded glass, two-story four-sided rear bay, hipped dormers each slope, tall brick chimney, four 1/1 facade windows flanking entry.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `07de4535-4f12-4c2e-8155-84c97d545f1c` v4, score 33.9, dist 6.1 m,
area 252 m², name None, sources Microsoft ML Buildings.
identity_held: nearest 6.1m assumptive, score33.9
Anchor = footprint ring vertex-mean (-95.38464027, 35.75304277), never the NRHP point
(-95.38461059999997, 35.75314162300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7×21.6 m block on footprint axes (u at 68.2°, front +v),
   hip roof, eave 9 m / total 12 m.
2. Openings/features: 4 front / 4 side bays over 3 floor band(s); porch2,dormer4,chimney1,bay.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.62, 0.3, 0.24, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 6.1m assumptive, score33.9") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003159 Coss, V. R., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 6.1m assumptive, score33.9
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story red-brick house ~50x75ft red-tile hipped roof, two large one-story square porches front/west, two-story enclosed rear porch, east projecting wing leaded glass, two-story four-sided rear bay, hipped dormers each slope, tall brick chimney, four 1/1 facade windows flanking entry. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, rema Model: 1. Massing: footprint-rooted 13.7×21.6 m block on footprint axes (u at 68.2°, front +v), hip roof, eave 9 m / total 12 m. 2. Openings/features: 4 front / 4 side bays over 3 floor band(s); porch2,dormer4,chimney1,bay. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.62, 0.3, 0.24, 1], water table, bands;  Match: score 33.9, dist 6.1 m, area 252 m², name None, sources Microsoft ML Buildings. identity_held: nearest 6.1m assumptive, score33.9 Anchor = footprint ring vertex-mean (-95.38464027, 35.75304277), never the NRHP point (-95.38461059999997, 35.75314162300003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 10 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 6.1m assumptive, score33.9
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Three-story red-brick house ~50x75ft red-tile hipped roof, two large one-story square porches front/west, two-story enclosed rear porch, east projecting wing leaded glass, two-story four-sided rear bay, hipped dormers each slope, tall brick chimney, four 1/1 facade windows flanking entry. Evidence quality: nomination Stage-5 fix components: porch_gable, dormer (evidence-supported: porch_gable, dormer; unsupported/generic: none); triangles 1216->1238, bbox [28.7, 12.6, 22.8]->[28.7, 12.6, 22.8] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
