---
nrhp_ref: '74000602'
name: Broom, Jacob, House
state: delaware
county: new_castle
city: Montchanin
address: 1 mi. NW of Wilmington
gers_id: 195e2685-fc12-4a23-b96d-cfbf6f754242
overture_version: 2
status: finished
lon: -75.57837203333332
lat: 39.780186533333335
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000602
anchor:
  lon: -75.57837203333332
  lat: 39.780186533333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000af0221fe06e552c030134548dde34340cd7a8c4d06e552c078279f1edbe34340818af4ec03e552c07d827ae9dce3434087927f1c03e552c09688015cdae34340429369d9ffe452c0a1ce26d1dce3434017563bd400e552c064062ae3dfe3434093c7d3f203e552c05ff30588dde3434063e4767904e552c0cf60f82ddfe34340af0221fe06e552c030134548dde34340
  bbox:
  - -75.5785518
  - 39.7801013
  - -75.5781158
  - 39.78027
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000602 — Broom, Jacob, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate (verified by
`cmp` after final render fixes; stages regenerated from the same script).
Status held, pending independent judge. No Mapillary used; NPS photos sufficient.

## Match decision
Identity confidence: confident — name Jacob Broom House, point-in-footprint; footprint is whole extant mansion. Chosen GERS 195e2685-fc12-4a23-b96d-cfbf6f754242 v2,
score 106.2, dist 0.0 m, area 340.2 m2,
Overture height 6.088386535644531, name 'Jacob Broom House', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'Jacob Broom House'"].
NRHP point [-75.57825868199996, 39.780181586000026] (never the anchor).
Anchor = footprint ring vertex-mean (-75.57837203333332, 39.780186533333335), unverified.

## Evidence
"The Broom section, four bays and two-and-one-half stories, now comprises the left-hand portion of the house including the main entrance" and "a substantial wing added on the south side ... designed to harmonize with the original structure" (Text Sec.7); Photos p.1 viewed.

## Model / stages
1. Massing: Broom west block (4 bays, eave 7.0, ridge 10.0, 2 dormers, entrance porch) + later south/east wing (eave 5.8, ridge 8.8, 3 dormers) as extant form; wing flagged as later addition, not 1795 fabric.
2. Openings/features: bays/doors/windows per Sec.7 + photos; unseen elevations follow documented rhythm.
3. Materials/refinement: palette/texture, cornices/bands, chimneys/dormers/portico details as documented; render checked, obvious errors fixed (porch/roof/bracket fixes before stage-3 was saved).

Heights: eave 7.0 m, total 10.2 m (see sculpt.py SPEC note).

## Uncertainties
Wing is modelled because it is inside the matched footprint/extant house; original-vs-wing junction approximated at footprint step; unseen bays inferred; anchor unverified.

## Judge reviews

# Judge NJ9 — 74000602 Broom, Jacob, House (separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: The later south/east wing is modelled as a deep, six-bay block that dominates the four-bay Broom section more than in the nomination photo, where the wing reads lower, narrower and recessed behind a connecting section.
footprintProblem: none

Justification: Massing/roof 3.5 — offset gabled Broom block (2.5 storeys) plus lower harmonising wing reproduces the stepped extant form in the photo; wing depth/scale is overstated. Openings/bays 3.5 — Broom front has the documented four bays plus entrance, regular rhythm throughout; wing six-bay both-floor rhythm and missing upper/wing shutters are less supported. Features 3.5 — flat entrance porch, two Broom dormers, three wing dormers and chimneys all present as photographed; porch roof reads thin/floating in render. Materials/color 3.5 — pale stucco, dark roof and dark shutters match the B&W photo. Footprint fit 3.5 — two rectangles fill the stepped named footprint (340 m2) with the junction at the footprint step; wing is later fabric inside the matched footprint, correctly flagged in README.
Identity confidence: confident — Overture name "Jacob Broom House", point-in-footprint. Evidence: cached Text Sec.7 (four-bay 2.5-storey Broom section, later south wing) and Photos p.1; candidate rendered to judge-scratch-NJ9/74000602-render.png and viewed.
