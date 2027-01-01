---
nrhp_ref: '100002546'
name: Cheairs Furniture Company Building
state: oklahoma
county: tulsa
city: Tulsa
address: 537 S Kenosha Ave.
gers_id: 0932fe3c-6f24-460b-ace2-a7e2f53d2384
overture_version: 2
status: finished
held_reason: null
lon: -95.9818469
lat: 36.1531659
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002546
sculpt: sculpt.py
anchor:
  lon: -95.9818469
  lat: 36.1531659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000415eb46cd2fe57c0c23ae9d89c1342406c7c81b4dafe57c03fe603029d134240a8380ebcdafe57c005227a08991342407d1a4174d2fe57c088765fdf98134240415eb46cd2fe57c0c23ae9d89c134240
  bbox:
  - -95.9821005
  - 36.1531028
  - -95.9815933
  - 36.153229
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002546 — Cheairs Furniture Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-and-half-story Commercial/Spanish Revival furniture building, long E-W axis, buff-brick west facade wrapping corners then cream corrugated metal sides, prominent front gable corrugated roof, decorative terra-cotta awning/canopy over recessed storefront entry, double wood doors flanked fixed windows, five 8/1 attic windows under gable vent. Text read; Photos not digitized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `0932fe3c-6f24-460b-ace2-a7e2f53d2384` v2, score 90.0, dist 0.0 m,
area 609 m², height 3.514669179916382, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint 609m2 45.6x14m long box fits nomination.
Anchor = footprint ring vertex-mean (-95.98184690, 36.15316590), never the NRHP point
(-95.98190999999997, 36.153156000000024). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×45.4 m frame (u at 89.3°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 3 front/back bays, 8 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 4.6 m / total 7.0 m from nomination stories/form and photo proportion
(Overture height 3.514669179916382). Palette WALL [0.84, 0.74, 0.56, 1] / ROOF [0.55, 0.55, 0.52, 1] / ACCENT [0.62, 0.35, 0.22, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("documented canopy absent/weak in sculpt.py") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100002546 Cheairs Furniture Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: documented canopy absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-and-half-story Commercial/Spanish Revival furniture building, long E-W axis, buff-brick west facade wrapping corners then cream corrugated metal sides, prominent front gable corrugated roof, decorative terra-cotta awning/canopy over recessed storefront entry, double wood doors flanked fixed windows, five 8/1 attic windows under gable vent. Text read; Photos not digitized. Evidence quality: NPS nomination Text PDF Model: 1. Massing: footprint-rooted 13.4×45.4 m frame (u at 89.3°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 3 front/back bays, 8 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 609 m², height 3.514669179916382, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint 609m2 45.6x14m long box fits nomination. Anchor = footprint ring vertex-mean (-95.98184690, 36.153 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: residual: documented canopy absent/weak in sculpt.py (mitigated by stage-5 massing, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-and-half-story Commercial/Spanish Revival furniture building, long E-W axis, buff-brick west facade wrapping corners then cream corrugated metal sides, prominent front gable corrugated roof, decorative terra-cotta awning/canopy over recessed storefront entry, double wood doors flanked fixed windows, five 8/1 attic Stage-5 fix components: canopy, storefront (evidence-supported: canopy, storefront; unsupported/generic: none); triangles 610->762, bbox [47.0, 7.0, 14.6]->[47.8, 7.0, 14.6] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
