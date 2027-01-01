---
nrhp_ref: '95001499'
name: Haywood Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 307 NE 2nd
gers_id: af87188a-afcf-4692-8537-b6991183f624
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50716622
lat: 35.46986609
eave_height_m: 8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001499
sculpt: sculpt.py
anchor:
  lon: -97.50716622
  lat: 35.46986609
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000248e869d736058c07eb2182b20bc4140e9baf083736058c0eb353d2828bc4140120654ee746058c00fb0fb3328bc4140295f2bfc746058c07d5ef1d423bc4140ed6e545d766058c0a0d8afe023bc4140d5157d4f766058c0e5304e3228bc4140ec0cf8a1776058c074eb353d28bc414028e08dbb776058c0ea20544e20bc4140248e869d736058c07eb2182b20bc4140
  bbox:
  - -97.5073079
  - 35.4697317
  - -97.5070505
  - 35.469978
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001499 — Haywood Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick Commercial Style c.1926/1938, flat built-up roof, 25 ft front with two storefronts and two paired second-floor windows, unadorned sides/rear few double-hung windows/doors, decorative tile/striped storefront in photo.

## Match decision

Chosen GERS `af87188a-afcf-4692-8537-b6991183f624` v2, score 90.0, dist 0.0 m,
area 500.2 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Footprint 23 m wide vs 25 ft (7.6 m) front: merged; modelled eastern documented-width portion, flagged.
Anchor = footprint ring vertex-mean (-97.50716622, 35.46986609), never the NRHP point
(-97.50713815799998, 35.469772886000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.2×27.2 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 2 front bays, 9 side bays, 2 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,signband); sign lettering not modelled.

Heights eave 8 m / total 8.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 95001499 Haywood Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story brick Commercial Style c.1926/1938, flat built-up roof, 25 ft front with two storefronts and two paired second-floor windows, unadorned sides/rear few double-hung windows/doors, decorative tile/striped storefront in photo. Model: 1. Massing: footprint-rooted 8.2×27.2 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 2 front bays, 9 side bays, 2 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,signband); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 500.2 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Footprint 23 m wide vs 25 ft (7.6 m) front: merged; modelled eastern documented-width portion, flagged. Anchor = footprint ring vertex-mean (-97.50716622, 35.46986609), never the NRHP poi Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story brick Commercial Style c.1926/1938, flat built-up roof, 25 ft front with two storefronts and two paired second-floor windows, unadorned sides/rear few double-hung windows/doors, decorative tile/striped storefront in Stage-5 fix components: storefront, reveals (evidence-supported: storefront, reveals; unsupported/generic: none); triangles 828->876, bbox [8.3, 8.8, 27.6]->[8.3, 8.8, 27.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
