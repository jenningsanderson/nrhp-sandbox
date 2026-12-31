---
nrhp_ref: 80000285
name: Goodall-Woods Law Office
state: new-hampshire
county: grafton
city: Bath
address: NE of Bath on U.S. 302
gers_id: bae9625e-b83c-4209-9174-e2da6854d03e
overture_version: 1
status: finished
held_reason: null
lon: -71.9441446
lat: 44.1766554
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000285
sculpt: sculpt.py
anchor:
  lon: -71.9441446
  lat: 44.1766554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b041ba336efc51c09182024a9e164640448bc7a06efc51c0a497079f9c1646407c37cc866bfc51c04667f4fe9a164640b14d2a1a6bfc51c03352efa99c164640b041ba336efc51c09182024a9e164640
  bbox:
  - -71.9442522
  - 44.1766051
  - -71.944037
  - 44.1767056
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000285 — Goodall-Woods Law Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1816 small 2-story brick law office/house, unusual 2-story bow projection facing west, 4 6/6 sash granite lintels fixed slat shutters in bow, 11 in rectangular portion, 6-panel north entrance semicircular fanlight, gabled main roof, bow half-domed roof crowned balustrade, cut-granite foundation, wooden rear ell ex-carriage shed. Photo: bow right with balustrade+chimney in bow, arched door, shuttered sash.

## Match decision

Chosen top candidate score 35.8 dist 4.2m 97m2 16x6m rectangle (bow smoothed in outline); rejected eaca3c5e larger northern block.
Chosen GERS `bae9625e-b83c-4209-9174-e2da6854d03e` v1, score 35.8, dist 4.2 m,
area 97.1 m², name None, sources OpenStreetMap.
Identity: confident (score 35.8, 4.2m, margin over next).
Anchor = footprint ring vertex-mean (-71.9441446, 44.1766554), never the NRHP point
(-71.94401466999994, 44.176591045000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -20°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): modelled wooden rear ell/ex-carriage shed at the east end (clapboard-light walls, carriage doors; placement inferred, not in chosen footprint); bow balustrade rebuilt on a flat crown platform with joined top rail — posts no longer float on the cone slope. Regression check: bow sash and shuttered rectangular sash rhythm unchanged.

Heights eave 6.0 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000285 Goodall-Woods Law Office
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Rear wooden ell/carriage shed is missing and bow balustrade posts float on the cone roof.
footprintProblem: fragment
Two-story brick block with west bow projection and half-domed bow roof is recognisable.
Bow sash, north arched door with fanlight and shuttered rectangular sash follow Section 7.
Balustrade is present but posts sit on the sloped cone; chimney in bow is correct.
Footprint smooths the bow and excludes the rear ell, so fit is fragmentary.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Rear ell placement inferred outside chosen footprint; bow roof is cone/platform approximation of half-dome.
footprintProblem: fragment
Improvement on prior 3.4: wooden rear ell/carriage shed added and balustrade now stands on flat crown platform with joined rail, posts no longer floating.
Bow and shuttered sash rhythm unchanged/regular, no regression.
