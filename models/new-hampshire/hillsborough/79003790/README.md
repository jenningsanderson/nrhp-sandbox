---
nrhp_ref: 79003790
name: Zimmerman House
state: new-hampshire
county: hillsborough
city: Manchester
address: 223 Heather St.
gers_id: 358e018a-0ef5-46e1-9bd7-f4e1670af013
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.46285578333334
lat: 43.02175706666667
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003790
sculpt: sculpt.py
anchor:
  lon: -71.46285578333334
  lat: 43.02175706666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f898fedb9bdd51c0cb9d3ea7c5824540abd0402c9bdd51c0f949b54fc7824540256717c2a0dd51c074113a43cc824540d196cee2a0dd51c038f988f3cb824540fbb6bb62a1dd51c0b500c864cc8245400cace3f8a1dd51c0f7f58df9ca824540c0fdca94a0dd51c05d9324bec9824540ba5400e7a0dd51c028f62bf8c8824540ea23f0879fdd51c07651f4c0c7824540315d88d59fdd51c0652eba06c7824540cd6ca1759edd51c01ecaabcec58245401a80b2ce9ddd51c02f015361c7824540f898fedb9bdd51c0cb9d3ea7c5824540
  bbox:
  - -71.463011
  - 43.0216569
  - -71.462596
  - 43.0218626
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003790 — Zimmerman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/4/3/3/4 = 3.4 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Frank Lloyd Wright 1951 one-level Prairie/Usonian: floating concrete slab, massive central L chimney, tee plan, two bedrooms + two-car carport under long low floating gable roof deep overhangs, cypress interior; photo1 front small square clerestory band over brick, photo2 rear glass wall/doors under deep eaves.

## Match decision

confident: score35.8 dist4.2 area302, elongated tee footprint matches house+carport, next candidate 249m away. Chosen GERS `358e018a-0ef5-46e1-9bd7-f4e1670af013` v1, score 35.8,
dist 4.2 m, area 302.4 m². Anchor = footprint ring vertex-mean
(-71.46285578333334, 43.02175706666667), never the NRHP point [-71.46257507699994, 43.021659904000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -35.5°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Rectangular slab blanket replaced with tee-plan floating slab (notch open); massive L-shaped chimney with L cap; continuous gable lowered/flattened (ridge 4.7 -> 4.35 m) with deeper 1.3 m overhangs, carport roof aligned to same plane, tee-stem shed replaced with low gable; dark carport void back wall added. Clerestory regularity retained.

Heights eave 3.2 m / total 5.6 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79003790 Zimmerman House
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Restore the tee plan and floating-slab edge (no rectangular slab blanket), shape the massive L chimney, and lower/flatten the continuous gable with deeper overhangs.
footprintProblem: none

One-level long house, clerestory square band on the front, rear glass wall, carport on slim columns and brick/brown palette match both photos in broad terms; tee footprint match is credible.
Rectangular ground slab fills the tee notch, a shed-roof side wing and stepped separate carport roof break Wright's long low floating roof plane, and the chimney is a plain box with cap, not L-shaped.
Openings are regular and convincing, but cypress/glass detail and the dark carport void are only hinted, keeping features/materials at 3.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Roof is still three offset gable planes (main, tee stem, carport at a different ridge line), not Wright's one continuous low floating plane with deep overhangs.
footprintProblem: none
Tee-plan floating slab with open notch, L-shaped chimney and dark carport void are gains vs stage 3; clerestory band regularity retained.
Offsetting: lowered/flattened gables still fragment the silhouette and the L chimney reads as capped boxes rather than massive brickwork.
No net improvement vs prior 3.40.
