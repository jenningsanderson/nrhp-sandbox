---
nrhp_ref: '89002238'
name: Polk County Courthouse
state: nebraska
county: polk
city: Osceola
address: Courthouse Sq.
gers_id: a5e1161e-2372-41a8-971a-76e862d882f1
overture_version: 2
status: finished
held_reason: null
lon: -97.5474214
lat: 41.18027025
eave_height_m: 11.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002238
sculpt: sculpt.py
anchor:
  lon: -97.5474214
  lat: 41.18027025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009e55b0d7056358c0c5b189271697444077c311ff0b6358c05a9f724c1697444018bbd80f0c6358c0517f6209109744403e4d77e8056358c0bc9179e40f9744409e55b0d7056358c0c5b1892716974440
  bbox:
  - -97.5476112
  - 41.1801725
  - -97.5472316
  - 41.180368
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002238 — Polk County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed (S facade; S+E facades). 1921-22 Beaux Arts County Citadel, 98x68ft, two stories on raised basement, flat roof, entrances projecting on north and south facades (south principal), cream terra cotta + tan-grey brick, immense/colossal fluted terra cotta columns and brick pilasters with Corinthian composite capitals on entry pavilions, American eagles above columns, pronounced projecting cornice with acroteria/rosettes/consoles, rusticated brick basement, terra cotta window outlines/water table/base, three steps to entrances.

## Match decision

Chosen GERS `a5e1161e-2372-41a8-971a-76e862d882f1` v2, score 54.0, dist 11.0 m,
area 668.7 m², sources OpenStreetMap, Microsoft ML Buildings. Score 54.0, dist 11.0m, exact name 'Polk County Courthouse', margin 39.7 over sheriff's office; 31.5x21.1m vs documented 98x68ft (29.9x20.7m) incl. entry projections. Identity confident.
Anchor = footprint ring vertex-mean (-97.54742140, 41.18027025), never the NRHP point
(-97.54710269699996, 41.18024165600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.5×21.1 m frame (u at -0.9°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.

Heights eave 11.0 m / total 11.8 m. Eave 11.0m/total 11.8m from raised-basement+two-story form, consistent with Overture height 11.49m.
Palette wall [0.62, 0.55, 0.47], roof [0.36, 0.36, 0.38], accent [0.18, 0.2, 0.24],
texture brick, from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 89002238 Polk County Courthouse (independent judge ne1-4, did not sculpt)

Scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Rusticated basement renders near-black and the cream terra-cotta ornament (acroteria, rosettes, consoles, eagle capitals) is reduced to plain bands and blocks, under-reading the Beaux Arts contrast with the tan-grey brick.
footprintProblem: none

Evidence checked: nomination Section 7 text and Photos 1-2 in cache-ne1-4 (south facade; south+east), candidate render, sculpt.py/README.
Critique: Two stories on a raised basement, flat roof, projecting north/south entry pavilions, two colossal south columns with eagle/capital blocks, squared north pilasters, projecting cornice band, water table, three entrance steps, and regular tall bays (six plus centre on long facades, three on ends) all match the evidence; 31.5x21.1 m against documented 98x68 ft (29.9x20.7 m) is explained by entry projections. Deductions are material/ornamental: basement accent is far darker than rusticated brick in the photos, terra-cotta window outlines are absent, and cornice ornament is a plain band. Window regularity is excellent; silhouette check: eagles correctly blocks above columns, not spires/statues, no invented chimneys/dormers/signage. Identity confident by exact name and size convergence.
