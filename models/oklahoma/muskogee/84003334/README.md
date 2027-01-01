---
nrhp_ref: '84003334'
name: Trumbo, A. C., House
state: oklahoma
county: muskogee
city: Muskogee
address: 1321 W. Broadway St.
gers_id: 7aef5b08-a93a-4b0a-9546-d84ab2b20774
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 9.8m assumptive'
lon: -95.38408
lat: 35.75398407
eave_height_m: 8
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003334
sculpt: sculpt.py
anchor:
  lon: -95.38408
  lat: 35.75398407
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ba652c3f95d857c0b836f9d280e04140dd3b0f9395d857c0542f09617fe04140b4ab90f293d857c0a8ebe4677ee04140a9d2606493d857c088b25cdb80e04140cc63288293d857c0be69faec80e041407f3f468a92d857c0e047da3285e04140b4d9a21694d857c0d351691f86e041409cc5e63e94d857c0276a696e85e04140d15f43cb95d857c01b74f85a86e0414048beb78e96d857c004e275fd82e0414090e3e20396d857c076cb69aa82e0414066c0594a96d857c02f675b7281e04140ba652c3f95d857c0b836f9d280e04140
  bbox:
  - -95.3841893
  - 35.7538576
  - -95.3839441
  - 35.7541002
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: nearest
    9.8m assumptive'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003334 — Trumbo, A. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

2.5-story stucco house ~60x100ft low hipped roof cross gable front, two-story NW turret conical roof three 1/1 windows/floor, facade setbacks, canopied entry porch, enclosed rear porch, dormers rear/west, two brick chimneys, floriated stained-glass arched centerpiece, blind arcade east wing.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `7aef5b08-a93a-4b0a-9546-d84ab2b20774` v4, score 30.2, dist 9.8 m,
area 361 m², name None, sources Microsoft ML Buildings.
identity_held: nearest 9.8m assumptive
Anchor = footprint ring vertex-mean (-95.38408000, 35.75398407), never the NRHP point
(-95.38396630799997, 35.75378538100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×30 m block on footprint axes (u at 173.1°, front +v),
   hip roof, eave 8 m / total 11 m.
2. Openings/features: 5 front / 5 side bays over 2 floor band(s); turret,canopy,dormer,chimney2.
3. Refinement: stucco wall palette [0.88, 0.84, 0.74, 1], roof [0.4, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 9.8m assumptive") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003334 Trumbo, A. C., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 9.8m assumptive
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 2.5-story stucco house ~60x100ft low hipped roof cross gable front, two-story NW turret conical roof three 1/1 windows/floor, facade setbacks, canopied entry porch, enclosed rear porch, dormers rear/west, two brick chimneys, floriated stained-glass arched centerpiece, blind arcade east wing. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, r Model: 1. Massing: footprint-rooted 20×30 m block on footprint axes (u at 173.1°, front +v), hip roof, eave 8 m / total 11 m. 2. Openings/features: 5 front / 5 side bays over 2 floor band(s); turret,canopy,dormer,chimney2. 3. Refinement: stucco wall palette [0.88, 0.84, 0.74, 1], roof [0.4, 0.36, 0.32, 1], water table, bands; Match: score 30.2, dist 9.8 m, area 361 m², name None, sources Microsoft ML Buildings. identity_held: nearest 9.8m assumptive Anchor = footprint ring vertex-mean (-95.38408000, 35.75398407), never the NRHP point (-95.38396630799997, 35.75378538100006). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 9.8m assumptive
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 2.5-story stucco house ~60x100ft low hipped roof cross gable front, two-story NW turret conical roof three 1/1 windows/floor, facade setbacks, canopied entry porch, enclosed rear porch, dormers rear/west, two brick chimneys, floriated stained-glass arched centerpiece, blind arcade east wing. Evidence quality: Stage-5 fix components: porch_gable, arches, dormer (evidence-supported: porch_gable, arches, dormer; unsupported/generic: none); triangles 906->1002, bbox [24.4, 11.6, 34.4]->[24.4, 11.6, 34.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
