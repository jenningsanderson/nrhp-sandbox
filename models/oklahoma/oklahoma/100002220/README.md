---
nrhp_ref: '100002220'
name: First National Bank and Trust Company Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 120 N. Robinson Ave. and 111 N. Broadway Ave.
gers_id: f6b49d7c-b9ea-40e1-a1ba-9192fae29d0c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51607108
lat: 35.46845892
eave_height_m: 118
total_height_m: 128
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002220
sculpt: sculpt.py
anchor:
  lon: -97.51607108
  lat: 35.46845892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000527fbdc2026158c085436ff1f0bb41402f089bf0016158c0c604ebeef0bb4140411768d2016158c070f4e791f5bb4140ac2c1be7006158c0a0788489f5bb41404df6cfd3006158c0c2fa3f87f9bb414065389ecf006158c05bc70270fdbb414097c05202076158c0a8ee80a1fdbb4140c6692d71096158c0d29b40c7fdbb41406b2ffda60b6158c0ddd330d7fdbb4140b30c71ac0b6158c0023a820afdbb4140c44950b20b6158c0a922cb38fcbb414083b6e6d80b6158c0f91972c7f6bb4140b86d84ea0b6158c01312c4d4f1bb4140e8082af40b6158c049b5f40df1bb414000efd3a70b6158c0b4f51d0df1bb414006989e550b6158c01f36470cf1bb4140a3265536076158c097ae601bf1bb4140da14d918056158c0ea7ea9faf0bb4140527fbdc2026158c085436ff1f0bb4140
  bbox:
  - -97.5163546
  - 35.4682902
  - -97.5156745
  - 35.4686841
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002220 — First National Bank and Trust Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Thirty-three-story Art Deco tower in gray Indiana limestone with silver aluminum ornament, setbacks at floors 22/26/28/30/32, hipped aluminum-ribbed roof, tapered octagonal aluminum beacon and lightning rod, elaborate Robinson entrance and storefronts; wings/additions form part of the complex. Mapillary not used.

## Match decision

Chosen GERS `f6b49d7c-b9ea-40e1-a1ba-9192fae29d0c` v2, score 50.9, margin 26.6 over next coordinator candidate, dist 2.6 m, area 2493.0 m2, Overture name
"First National Center", sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.51607108, 35.46845892), never the NRHP point
([-97.51637699999998, 35.468447000000026]). Identity/evidence flags: identity confident; complex wings/additions simplified into stepped tower massing.

## Model / stages / palette / heights

1. Massing: footprint-rooted 59.6 x 42.4 m frame at -1.4 degrees
   (footprint fill 0.95), roof/massing form `firstnational` from the evidence above.
2. Openings/features: 13-bay principal rhythm and 33-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.82, 0.78, 0.68, 1], roof [0.62, 0.65, 0.68, 1], accent [0.25, 0.42, 0.52, 1], texture `stone`.
Heights eave 118 m / total 128 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100002220 First National Bank and Trust Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Thirty-three-story Art Deco tower in gray Indiana limestone with silver aluminum ornament, setbacks at floors 22/26/28/30/32, hipped aluminum-ribbed roof, tapered octagonal aluminum beacon and lightning rod, elaborate Robinson entrance and storefronts; wings/additions form part of the complex. Model: 1. Massing: footprint-rooted 59.6 x 42.4 m frame at -1.4 degrees (footprint fill 0.95), roof/massing form `firstnational` from the evidence above. 2. Openings/features: 13-bay principal rhythm and 33-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, por Match: score 50.9, margin 26.6 over next coordinator candidate, dist 2.6 m, area 2493.0 m2, Overture name "First National Center", sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.51607108, 35.46845892), never the NRHP po Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Thirty-three-story Art Deco tower in gray Indiana limestone with silver aluminum ornament, setbacks at floors 22/26/28/30/32, hipped aluminum-ribbed roof, tapered octagonal aluminum beacon and lightning rod, elaborate Robinson entrance and storefronts; wings/additions form part of the Stage-5 fix components: storefront, reveals (evidence-supported: storefront, reveals; unsupported/generic: none); triangles 12772->12820, bbox [60.8, 131.0, 44.5]->[60.8, 131.0, 44.5] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
