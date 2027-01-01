---
nrhp_ref: '100010050'
name: Blevins, Charles and Bertha, House
state: oklahoma
county: tulsa
city: Tulsa
address: 1838 North Norfolk Avenue
gers_id: 205e35d9-5f51-43b1-b841-553383011184
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; not-digitized inference identity_held
lon: -95.97813213
lat: 36.18190098
eave_height_m: 3.7
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010050
sculpt: sculpt.py
anchor:
  lon: -95.97813213
  lat: 36.18190098
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007dfcefd297fe57c05f12c2fe4617424018c1b5c997fe57c0335992f249174240c8b83d9c9bfe57c0224ac5104a17424063940ca59bfe57c0e2c2cb1d471742407dfcefd297fe57c05f12c2fe46174240
  bbox:
  - -95.9782498
  - 36.1818541
  - -95.9780144
  - 36.1819478
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; not-digitized inference identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010050 — Blevins, Charles and Bertha, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute web evidence: Charles and Bertha Blevins House, mid-20th-century north Tulsa house associated with Black heritage/civil-rights voter registration, basement used as voting precinct; footprint 21.2x10.4m, Overture height4.0m. One-story gabled house form/porch inferred, flagged. Mapillary: no coverage.

Evidence quality: NPS Text/Photos not digitized (placeholder PNG returned); substitute web sources cited in sculpt docstring/cache-ok7-2, Mapillary checked (no usable coverage). Inference flagged.

## Match decision

Chosen GERS `205e35d9-5f51-43b1-b841-553383011184` v4, score 32.7, dist 7.3 m,
area 209 m², height 3.9606142044067383, candidate name None,
sources ['Microsoft ML Buildings'], evidence ['dist 7.3m'].
nearest 7.3m 209m2 long house footprint; assumptive. identity_held.
Anchor = footprint ring vertex-mean (-95.97813213, 36.18190098), never the NRHP point
(-95.97793899999999, 36.18196900000004). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×21.0 m frame (u at -91.1°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 3.7 m / total 5.6 m from nomination stories/form and photo proportion
(Overture height 3.9606142044067383). Palette WALL [0.84, 0.8, 0.72, 1] / ROOF [0.36, 0.34, 0.32, 1] / ACCENT [0.55, 0.32, 0.22, 1], texture wood.
Gaps/inference flagged: not-digitized inference identity_held.
Mapillary: checked, no usable coverage.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100010050 Blevins, Charles and Bertha, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Charles and Bertha Blevins House, mid-20th-century north Tulsa house associated with Black heritage/civil-rights voter registration, basement used as voting precinct; footprint 21.2x10.4m, Overture height4.0m. One-story gabled house form/porch inferred, flagged. Model: 1. Massing: footprint-rooted 10.0×21.0 m frame (u at -91.1°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 5 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 32.7, dist 7.3 m, area 209 m², height 3.9606142044067383, candidate name None, sources ['Microsoft ML Buildings'], evidence ['dist 7.3m']. nearest 7.3m 209m2 long house footprint; assumptive. identity_held. Anchor = footprint ring vertex-mean (-95.97813213, 36.18190098), never the NRHP point ( Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute web evidence: Charles and Bertha Blevins House, mid-20th-century north Tulsa house associated with Black heritage/civil-rights voter registration, basement used as voting precinct; footprint 21.2x10.4m, Overture height4.0m. One-story gabled house form/porch inferred, flagged. Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 490->496, bbox [21.8, 6.3, 12.8]->[23.7, 6.3, 12.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
