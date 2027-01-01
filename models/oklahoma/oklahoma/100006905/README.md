---
nrhp_ref: '100006905'
name: Jurhee Apartments
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1312-1316 North Francis Ave.
gers_id: 82ac1c73-d5ce-4dd3-8bd8-396bc96c3bb2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52698551
lat: 35.482003
eave_height_m: 8.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006905
sculpt: sculpt.py
anchor:
  lon: -97.52698551
  lat: 35.482003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cb86904eb86158c06709d748b7bd414011e56613bb6158c06709d748b7bd414011e56613bb6158c04ba07719b4bd414036069d10ba6158c04ba07719b4bd414036069d10ba6158c00b05114eb0bd414011e56613bb6158c00b05114eb0bd41404785fb12bb6158c018778368adbd4140cb86904eb86158c018778368adbd4140cb86904eb86158c06709d748b7bd4140
  bbox:
  - -97.5270432
  - 35.4818545
  - -97.5268742
  - 35.4821559
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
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

# 100006905 — Jurhee Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: post-WWII FHA-financed veterans apartment building with modest Early Modern/midcentury elements, also Rene Apartments. Two-story massing and bay rhythm inferred from footprint/height. Mapillary not used.

## Match decision

Chosen GERS `82ac1c73-d5ce-4dd3-8bd8-396bc96c3bb2` v2, score 90.0, margin 62.1 over next coordinator candidate, dist 0.0 m, area 438.8 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52698551, 35.48200300), never the NRHP point
([-97.52692599999995, 35.482030000000066]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized; story count inferred.

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.7 x 15.0 m frame at 90.0 degrees
   (footprint fill 0.86), roof/massing form `jurhee` from the evidence above.
2. Openings/features: 9-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.7, 0.55, 0.42, 1], roof [0.4, 0.38, 0.36, 1], accent [0.88, 0.86, 0.8, 1], texture `brick`.
Heights eave 8.5 m / total 9.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100006905 Jurhee Apartments
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: post-WWII FHA-financed veterans apartment building with modest Early Modern/midcentury elements, also Rene Apartments. Two-story massing and bay rhythm inferred from footprint/height. Model: 1. Massing: footprint-rooted 32.7 x 15.0 m frame at 90.0 degrees (footprint fill 0.86), roof/massing form `jurhee` from the evidence above. 2. Openings/features: 9-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower/ Match: score 90.0, margin 62.1 over next coordinator candidate, dist 0.0 m, area 438.8 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.52698551, 35.48200300), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: post-WWII FHA-financed veterans apartment building with modest Early Modern/midcentury elements, also Rene Apartments. Two-story massing and bay rhythm inferred from Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 1060->1066, bbox [16.8, 8.5, 32.8]->[16.8, 8.5, 32.8] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
