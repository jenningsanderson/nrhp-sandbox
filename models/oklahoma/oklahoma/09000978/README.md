---
nrhp_ref: 09000978
name: Citizens Bank Tower
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2200 N. Classen Blvd.
gers_id: 3cd1af67-e588-496c-a169-a0257e28b0a6
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point wildly
  wrong; named tower footprint only, complex additions not modelled'
lon: -97.53077196
lat: 35.49186969
eave_height_m: 82
total_height_m: 87.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000978
sculpt: sculpt.py
anchor:
  lon: -97.53077196
  lat: 35.49186969
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000021037976f96158c06f449cf3f8be4140af8916eafa6158c09b311697f4be4140392ba226fa6158c0006d50a0f4be4140921a7f47f96158c085cda55df1be4140bd5de5bff66158c0f640d076f1be414059840772f56158c047eb0324f5be41403491e398f66158c051b52792f9be414094de37bef66158c0154152faf8be414021037976f96158c06f449cf3f8be4140
  bbox:
  - -97.5309396
  - 35.4917409
  - -97.5306058
  - 35.4919913
publishable: false
footprint_problem: complex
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
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    wildly wrong; named tower footprint only, complex additions not modelled'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000978 — Citizens Bank Tower

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Twenty-story hexagonal tower, 287 ft tall, recessed base, post-tensioned concrete hexagonal core, gold louvers on north/east/west sides, south terraced balconies, sculpted crown/penthouse and marble/concrete base; triangular retail wing, garage and utility building are separate complex parts. Mapillary not used.

## Match decision

Chosen GERS `3cd1af67-e588-496c-a169-a0257e28b0a6` v1, corrected-coordinate match, dist 2.7 m, area 560.2 m2, Overture name
"The Classen High Rise Apartments", sources ["OpenStreetMap"]. NRHP point is in western Oklahoma and unusable; NPS corrected coordinate is beside the named 21-floor Classen/Citizens Bank Tower footprint.
Anchor = footprint ring vertex-mean (-97.53077196, 35.49186969), never the NRHP point
([-99.72733716599998, 34.600158994000026]). Identity/evidence flags: identity_held: NRHP point wildly wrong; named tower footprint only, complex additions not modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.3 x 23.1 m frame at 59.8 degrees
   (footprint fill 0.70), roof/massing form `citizens_hex` from the evidence above.
2. Openings/features: 6-bay principal rhythm and 21-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.78, 0.74, 0.68, 1], roof [0.55, 0.52, 0.48, 1], accent [0.85, 0.62, 0.16, 1], texture `concrete`.
Heights eave 82 m / total 87.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): service/garage bay door with header on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point wildly wrong; named tower footprint only, complex additions not modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000978 Citizens Bank Tower
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point wildly wrong; named tower footprint only, complex additions not modelled
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Twenty-story hexagonal tower, 287 ft tall, recessed base, post-tensioned concrete hexagonal core, gold louvers on north/east/west sides, south terraced balconies, sculpted crown/penthouse and marble/concrete base; triangular retail wing, garage and utility building are separate complex parts. Model: 1. Massing: footprint-rooted 28.3 x 23.1 m frame at 59.8 degrees (footprint fill 0.70), roof/massing form `citizens_hex` from the evidence above. 2. Openings/features: 6-bay principal rhythm and 21-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch Match: corrected-coordinate match, dist 2.7 m, area 560.2 m2, Overture name "The Classen High Rise Apartments", sources ["OpenStreetMap"]. NRHP point is in western Oklahoma and unusable; NPS corrected coordinate is beside the named 21-floor Classen/Citizens Bank Tower footprint. Anchor = footprint ring ver Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point wildly wrong; named tower footprint only, complex additions not modelled
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Twenty-story hexagonal tower, 287 ft tall, recessed base, post-tensioned concrete hexagonal core, gold louvers on north/east/west sides, south terraced balconies, sculpted crown/penthouse and marble/concrete base; triangular retail wing, garage and utility building are separate complex Stage-5 fix components: service, reveals (evidence-supported: service, reveals; unsupported/generic: none); triangles 6742->6782, bbox [32.9, 89.7, 34.8]->[33.6, 89.7, 35.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
