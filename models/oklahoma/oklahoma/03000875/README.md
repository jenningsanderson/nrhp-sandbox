---
nrhp_ref: 03000875
name: Citizens State Bank
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1112 Northwest 23rd
gers_id: ed4a7577-f9f3-4d65-b145-85674e0e9e10
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.53065318
lat: 35.49463324
eave_height_m: 3.0
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000875
sculpt: sculpt.py
anchor:
  lon: -97.53065318
  lat: 35.49463324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000003059260dff6158c02810768a55bf4140bf130e18ff6158c0c319b27048bf4140f1ba7ec1ee6158c0a5a4e25a48bf4140864c439eee6158c0ce82f52455bf41407d91d096f36158c0ecf7c43a55bf41403059260dff6158c02810768a55bf4140
  bbox:
  - -97.5311947
  - 35.4943956
  - -97.5301891
  - 35.494798
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000875 — Citizens State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Circular Gold Dome bank: 145 ft diameter gold geodesic aluminum dome rising 70 ft including 10 ft wall, gold cupola, concrete bents, encircling 10 ft canopy, orange/brown brick, black mosaic tile and ribbon windows. Mapillary not used.

## Match decision

Chosen GERS `ed4a7577-f9f3-4d65-b145-85674e0e9e10` v1, score 90.0, margin 70.0 over next coordinator candidate, dist 0.0 m, area 3953.3 m2, Overture name
"Vacant", sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.53065318, 35.49463324), never the NRHP point
([-97.53115308699995, 35.49459012900007]). Identity/evidence flags: identity confident; merged rectangular footprint includes additions/site extent; geodesic facets simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 89.1 x 43.3 m frame at 179.2 degrees
   (footprint fill 0.98), roof/massing form `gold_dome` from the evidence above.
2. Openings/features: 16-bay principal rhythm and 1-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.72, 0.42, 0.24, 1], roof [0.85, 0.62, 0.16, 1], accent [0.2, 0.22, 0.25, 1], texture `brick`.
Heights eave 3.0 m / total 21.3 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; dome/cupola volume with drum, cone and finial; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("gold dome reads clearly but sits in oversized merged footprint frame; bank walls/openings weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000875 Citizens State Bank
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: gold dome reads clearly but sits in oversized merged footprint frame; bank walls/openings weak
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Circular Gold Dome bank: 145 ft diameter gold geodesic aluminum dome rising 70 ft including 10 ft wall, gold cupola, concrete bents, encircling 10 ft canopy, orange/brown brick, black mosaic tile and ribbon windows. Model: 1. Massing: footprint-rooted 89.1 x 43.3 m frame at 179.2 degrees (footprint fill 0.98), roof/massing form `gold_dome` from the evidence above. 2. Openings/features: 16-bay principal rhythm and 1-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/t Match: score 90.0, margin 70.0 over next coordinator candidate, dist 0.0 m, area 3953.3 m2, Overture name "Vacant", sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.53065318, 35.49463324), never the NRHP point ([-97.53115 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: gold dome reads clearly but sits in oversized merged footprint frame; bank walls/openings weak
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Circular Gold Dome bank: 145 ft diameter gold geodesic aluminum dome rising 70 ft including 10 ft wall, gold cupola, concrete bents, encircling 10 ft canopy, orange/brown brick, black mosaic tile and ribbon Stage-5 fix components: canopy, dome, ribbon, reveals (evidence-supported: canopy, dome, ribbon, reveals; unsupported/generic: none); triangles 1376->2226, bbox [89.8, 21.3, 48.0]->[89.8, 21.8, 48.0] m. Credit given only for: massing, openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
