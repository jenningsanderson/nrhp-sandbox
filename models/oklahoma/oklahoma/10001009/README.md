---
nrhp_ref: '10001009'
name: Main Public Library
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 131 Dean McGee Ave
gers_id: da53987f-1fc3-4e47-8fd6-d58c1ba6981d
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point in wrong
  strip; named Carnegie Centre footprint used'
lon: -97.51611862
lat: 35.471168
eave_height_m: 16.5
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001009
sculpt: sculpt.py
anchor:
  lon: -97.51611862
  lat: 35.471168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006e8cf8a9056158c028e2636655bc41403cf6b3580a6158c0d4111b8755bc4140a77bf88d0a6158c08d486f1349bc4140f13c02c9056158c0649bafed48bc41406e8cf8a9056158c028e2636655bc4140
  bbox:
  - -97.5162692
  - 35.4709756
  - -97.5159707
  - 35.4713601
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
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    in wrong strip; named Carnegie Centre footprint used'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001009 — Main Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Four-story plus basement Modern Movement library, cast-stone/Harter panels, black granite/dark-brown brick foundation, flat roof with penthouses, south first-floor display windows, blank second-floor south wall, recessed third/fourth-floor window block with vertical concrete bands and striated panels. Mapillary not used.

## Match decision

Chosen GERS `da53987f-1fc3-4e47-8fd6-d58c1ba6981d` v1, corrected-coordinate match, dist 0.0 m, area 1099.8 m2, Overture name
"Carnegie Centre", sources ["OpenStreetMap"]. NRHP point falls in a 94 m2 strip north of the site; corrected Carnegie Centre coordinate falls inside the named four-floor former Main Public Library footprint.
Anchor = footprint ring vertex-mean (-97.51611862, 35.47116800), never the NRHP point
([-97.51644579499998, 35.47304305900008]). Identity/evidence flags: identity_held: NRHP point in wrong strip; named Carnegie Centre footprint used.

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.2 x 25.9 m frame at 88.9 degrees
   (footprint fill 0.99), roof/massing form `library` from the evidence above.
2. Openings/features: 13-bay principal rhythm and 4-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.82, 0.78, 0.68, 1], roof [0.36, 0.34, 0.33, 1], accent [0.2, 0.22, 0.25, 1], texture `stone`.
Heights eave 16.5 m / total 18.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point in wrong strip; named Carnegie Centre footprint used") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 10001009 Main Public Library
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point in wrong strip; named Carnegie Centre footprint used
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Four-story plus basement Modern Movement library, cast-stone/Harter panels, black granite/dark-brown brick foundation, flat roof with penthouses, south first-floor display windows, blank second-floor south wall, recessed third/fourth-floor window block with vertical concrete bands and striated panels. Model: 1. Massing: footprint-rooted 41.2 x 25.9 m frame at 88.9 degrees (footprint fill 0.99), roof/massing form `library` from the evidence above. 2. Openings/features: 13-bay principal rhythm and 4-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/towe Match: corrected-coordinate match, dist 0.0 m, area 1099.8 m2, Overture name "Carnegie Centre", sources ["OpenStreetMap"]. NRHP point falls in a 94 m2 strip north of the site; corrected Carnegie Centre coordinate falls inside the named four-floor former Main Public Library footprint. Anchor = footprint rin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point in wrong strip; named Carnegie Centre footprint used
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Four-story plus basement Modern Movement library, cast-stone/Harter panels, black granite/dark-brown brick foundation, flat roof with penthouses, south first-floor display windows, blank second-floor south wall, recessed third/fourth-floor window block with vertical concrete bands and striated Stage-5 fix components: storefront (evidence-supported: storefront; unsupported/generic: none); triangles 1368->1410, bbox [27.4, 18.0, 42.1]->[27.4, 18.0, 42.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
