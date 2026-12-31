---
nrhp_ref: 79000211
name: Lehoullier Building
state: new-hampshire
county: strafford
city: Somersworth
address: 161--169 Main St.
gers_id: 91dd7358-fcad-4348-aa14-88b71da82d5f
overture_version: 2
status: finished
held_reason: null
lon: -70.8622762875
lat: 43.2588720875
eave_height_m: 9.2
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000211
sculpt: sculpt.py
anchor:
  lon: -70.8622762875
  lat: 43.2588720875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dd161ba92db751c05d95fa6827a1454094a3005130b751c0403ad09e26a145401de6cb0b30b751c0113235ae24a14540f8aaf0c231b751c0f3322f2c24a14540225b4c2231b751c0312f76b11fa14540e271f6732fb751c025afce3120a145408e45894c2fb751c061fbc9181fa14540727d699b2cb751c03d9578e51fa14540dd161ba92db751c05d95fa6827a14540
  bbox:
  - -70.8624122
  - 43.2587615
  - -70.8620976
  - 43.2590152
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000211 — Lehoullier Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

c.1843-50 Greek Revival brick tenement, two stories over basement/commercial level, approx. 85x45 ft, nine bays long x three bays wide, splayed lintels, echinus moulding, projecting eaves, classical pediment on north end only, Main St tenement entries ~12 ft above street with single wooden porch (removed, doorways bricked), commercial basement, two large chimneys per tenement (asymmetric spacing), gray-painted brick, 2/2 sash (orig. 6/6), two-story rear wooden porch/stair. Photo viewed: north pedimented gable, 3-bay end + 2 attic windows, large chimneys, rear porch. Text+Photos PDFs digitized.

## Match decision

ASSUMPTIVE identity_held: top candidate score 23.4, dist 16.6 m (nearest, <=25 m), area 477.8 m2, OSM name 'Somersworth Historical Museum'; main block 25.9x13.6 m matches nomination 85x45 ft (25.9x13.7 m) exactly, long axis parallel Main St, west rear-porch block in footprint - size/name/road convergence. Next candidate 203.7 m away.
Chosen GERS `91dd7358-fcad-4348-aa14-88b71da82d5f` v2, score 23.4, dist 16.6 m,
area 477.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-70.8622762875, 43.2588720875), never the NRHP point
(-70.86216133299996, 43.25862353400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 11.5°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

Heights eave 9.2 m / total 13.8 m. Eave 9.2 = basement/commercial + two stories; ridge 12.6 gable; total 13.8 large chimneys.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 79000211 Lehoullier Building
Judge agent: separate judge
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Assumptive match needs identity confirmation; rear two-storey porch is a solid block and four chimneys are regularised vs asymmetric spacing.
footprintProblem: unsure-match
Main block 25.9x13.6 m matches nomination 85x45 ft almost exactly, supporting the assumptive identification.
Nine-bay Main St elevation, three-bay ends, attic pediment windows and grey-painted brick are correct.
Projecting eaves/echinus band and north entablature are present; former entry lintels are indicated.
Identity scrutiny: size/road/museum-name convergence is strong, but 16.6 m offset keeps footprint fit at 3.
