---
nrhp_ref: '84000311'
name: Bank of Bigheart
state: oklahoma
county: osage
city: Barnsdall
address: 308 W. Main St.
gers_id: 21e14632-c9e5-4d45-b1da-ccf014b8c6ed
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held size-convergence
  reassignment
lon: -96.16147132
lat: 36.56203158
eave_height_m: 7.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000311
sculpt: sculpt.py
anchor:
  lon: -96.16147132
  lat: 36.56203158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006f1e98ed540a58c03025372ff3474240ce4eab8d560a58c04e6cf420f34742400ff91d79560a58c05d8eb2d9ec474240b1c80ad9540a58c03f47f5e7ec4742406f1e98ed540a58c03025372ff3474240
  bbox:
  - -96.1615328
  - 36.5619156
  - -96.1614287
  - 36.5621089
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held size-convergence
    reassignment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000311 — Bank of Bigheart

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Bank of Bigheart two-story native sandstone coursed ashlar ~25x70ft, flat roof 3ft parapet except rear, adjoined east by two-story commercial, south facade large Richardsonian Romanesque arched window with voussoirs + single door, west side arched opening, nine 1/1 second-floor windows, storefront openings north end.

## Match decision

Chosen GERS `21e14632-c9e5-4d45-b1da-ccf014b8c6ed` v4, score 21.4, dist 18.6 m,
area 187.9 m², sources ['Microsoft ML Buildings']. REJECTED top 601.9m2 merged commercial row; chose idx1 score 21.4 dist 18.6m area 187.9m2 extents 21.2x8.9m vs nomination 21.3x7.6m size-convergence, identity_held.
Anchor = footprint ring vertex-mean (-96.16147132, 36.56203158), never the NRHP point
(-96.16173895199995, 36.56204671200004). Identity: identity_held size-convergence reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.2×8.9 m block on footprint axes
   (u at -88.8°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (3 front / 9 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture ashlar.
Heights eave 7.4 m / total 8.3 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: size-convergence reassignment") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84000311 Bank of Bigheart
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Bank of Bigheart two-story native sandstone coursed ashlar ~25x70ft, flat roof 3ft parapet except rear, adjoined east by two-story commercial, south facade large Richardsonian Romanesque arched window with voussoirs + single door, west side arched opening, nine 1/1 second-floor windows, storefront openings north end. Model: 1. Massing: footprint-rooted 21.2×8.9 m block on footprint axes (u at -88.8°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (3 front / 9 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt Match: score 21.4, dist 18.6 m, area 187.9 m², sources ['Microsoft ML Buildings']. REJECTED top 601.9m2 merged commercial row; chose idx1 score 21.4 dist 18.6m area 187.9m2 extents 21.2x8.9m vs nomination 21.3x7.6m size-convergence, identity_held. Anchor = footprint ring vertex-mean (-96.16147132, 36.56203 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
