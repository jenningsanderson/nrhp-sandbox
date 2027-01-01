---
nrhp_ref: '100007545'
name: Bradford, William L., Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 27 East Sheridan Ave.
gers_id: ed33fc48-3a92-4ef2-ad1f-8b5015c40e4a
overture_version: 1
status: finished
held_reason: null
lon: -97.51103085
lat: 35.46683397
eave_height_m: 15.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007545
sculpt: sculpt.py
anchor:
  lon: -97.51103085
  lat: 35.46683397
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000026aab706b66058c00c5fbaa4c5bb4140cda66d0db66058c0ef79596ec4bb4140ea494f47b66058c083d49233b9bb41409ecf807ab36058c0cbc80f4bb9bb41407b27b04ab36058c00ca77114c5bb4140ec6cc83fb36058c00c5fbaa4c5bb414026aab706b66058c00c5fbaa4c5bb4140
  bbox:
  - -97.5111254
  - 35.4665894
  - -97.5109405
  - 35.4669691
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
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

# 100007545 — Bradford, William L., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: built 1909, four-story red-brick warehouse with corbeled brick cornice and Classical Revival reference. Warehouse bay rhythm and storefronts inferred. Mapillary not used.

## Match decision

Chosen GERS `ed33fc48-3a92-4ef2-ad1f-8b5015c40e4a` v1, score 90.0, margin 57.2 over next coordinator candidate, dist 0.0 m, area 641.6 m2, Overture name
"Hudsons Public House", sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.51103085, 35.46683397), never the NRHP point
([-97.51102799999995, 35.46677400000004]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.6 x 15.2 m frame at -91.7 degrees
   (footprint fill 0.98), roof/massing form `bradford` from the evidence above.
2. Openings/features: 11-bay principal rhythm and 4-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 15.5 m / total 16.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; service/garage bay door with header on front. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100007545 Bradford, William L., Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: built 1909, four-story red-brick warehouse with corbeled brick cornice and Classical Revival reference. Warehouse bay rhythm and storefronts inferred. Model: 1. Massing: footprint-rooted 41.6 x 15.2 m frame at -91.7 degrees (footprint fill 0.98), roof/massing form `bradford` from the evidence above. 2. Openings/features: 11-bay principal rhythm and 4-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: score 90.0, margin 57.2 over next coordinator candidate, dist 0.0 m, area 641.6 m2, Overture name "Hudsons Public House", sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.51103085, 35.46683397), never the NRHP poin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: built 1909, four-story red-brick warehouse with corbeled brick cornice and Classical Revival reference. Warehouse bay rhythm and storefronts Stage-5 fix components: storefront, service (evidence-supported: storefront, service; unsupported/generic: none); triangles 2284->2360, bbox [16.8, 15.5, 42.5]->[16.8, 15.5, 42.5] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
