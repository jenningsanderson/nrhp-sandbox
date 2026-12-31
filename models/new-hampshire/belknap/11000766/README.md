---
nrhp_ref: 11000766
name: Federal Building
state: new-hampshire
county: belknap
city: Laconia
address: 719 Main St.
gers_id: f2c6bd53-20ed-4bce-a1bc-3893a9db9615
overture_version: 2
status: finished
held_reason: null
lon: -71.471402956
lat: 43.530593837
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000766
sculpt: sculpt.py
anchor:
  lon: -71.471402956
  lat: 43.530593837
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ca856f0624de51c0ac376a85e9c34540816bddbc27de51c0d1d446d0f3c345401ac80e852ade51c067e20cb4f1c34540500f1b7629de51c00f1945c5eec34540547bc7df2cde51c0c3e3912eecc34540652838062ede51c0740cc85eefc34540e7fd7f9c30de51c033c74d68edc34540b2bf47582fde51c01d07b9e6e9c345402f6b62812fde51c09a56afc7e9c3454083b4102e2ede51c049ac7b1ae6c345400609f6042ede51c0611c5c3ae6c3454031eaffc12cde51c0099b4bbbe2c34540798b2c3e2ade51c0672783a3e4c345409c757c6a2bde51c02488a9e3e7c34540ce925bee27de51c0beb6c887eac34540998235ce26de51c042453069e7c34540ca856f0624de51c0ac376a85e9c34540
  bbox:
  - -71.471717
  - 43.5303568
  - -71.4709488
  - 43.5308781
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000766 — Federal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Text read (Photos not digitized): 1939-40 Simplified Classical 2-story brick+granite Federal Building, H footprint (main block + hyphen + 1966 rear addition), facade west to Main St 11 bays 12/8 sash, central 3-bay temple front pediment + 2-story Doric pilasters, dentil cornice, marble entrance surround, granite stair/lampposts, granite foundation/cornice/pilasters/sills/lintels; main block 3 bays deep, hyphen 3 wide x 6 deep, addition 4 deep x 15 wide, same brick/granite detailing.

## Match decision

Confident: f2c6bd53 score90 point-in-footprint dist0 area1499.9m2; outline is exact H (main u-18.8..-3.5, hyphen v-8..8, addition u15.5..31 in sculpt frame).
Chosen GERS `f2c6bd53-20ed-4bce-a1bc-3893a9db9615` v2, score 90.0, dist 0.0 m,
area 1499.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.471402956, 43.530593837), never the NRHP point
(-71.47138899999999, 43.53055600000005).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at 28°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.

Heights eave 8.6 m / total 10.2 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 11000766 Federal Building
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Replace squat pyramid over temple front with proper pediment and dentil entablature.
footprintProblem: none
H-plan main block, hyphen and 1966 addition exactly follow point-in-footprint outline and Section 7.
Eleven-bay west facade, three-bay sides and regular hyphen/addition sash are disciplined and credible.
Central projection, columns, granite bands and broad stair read Simplified Classical, but pediment form is wrong.
Brick with granite trim palette correct; exact footprint fit is the strongest in tranche.
