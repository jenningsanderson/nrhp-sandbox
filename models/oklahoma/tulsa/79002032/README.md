---
nrhp_ref: '79002032'
name: Philtower
state: oklahoma
county: tulsa
city: Tulsa
address: 427 S. Boston Ave
gers_id: cf266760-f04c-49c5-a57e-800ed5a1229a
overture_version: 2
status: finished
held_reason: null
lon: -95.98870424
lat: 36.15222448
eave_height_m: 88
total_height_m: 104
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002032
sculpt: sculpt.py
anchor:
  lon: -95.98870424
  lat: 36.15222448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000cd50267f41ff57c0f18fad1d7b134240d73a27ac43ff57c0bd491d2e83134240b61d09ea4aff57c0ae94af157e1342407b08f4d349ff57c09217e30d7a134240769373bd48ff57c0769a160676134240cd50267f41ff57c0f18fad1d7b134240
  bbox:
  - -95.9889474
  - 36.1520393
  - -95.9883726
  - 36.1524408
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002032 — Philtower

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Philtower 1928, twenty-three story Gothic Revival office tower, buff brick/stone, steep verdigris pyramidal tile roof (aerial photo), setback upper floors, ornate Gothic ground floor with large pointed-arch entrance + paired arched windows above (photo), regular office grid.

## Match decision

Chosen GERS `cf266760-f04c-49c5-a57e-800ed5a1229a` v2, score 115.0, dist 0.0 m,
area 1285.8 m², sources ['OpenStreetMap']. score 115 point-in-footprint area 1286 name exact height 104.5m corroborates.
Anchor = footprint ring vertex-mean (-95.98870424, 36.15222448), never the NRHP point [-95.98875341299998, 36.15222313800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-17.39,26.06] v[-14.85,14.86] m on footprint axes
   (u at 23.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 88 m / total 104 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 79002032 Philtower
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Philtower 1928, twenty-three story Gothic Revival office tower, buff brick/stone, steep verdigris pyramidal tile roof (aerial photo), setback upper floors, ornate Gothic ground floor with large pointed-arch entrance + paired arched windows above (photo), regular office grid. Model: 1. Massing: footprint-rooted rect u[-17.39,26.06] v[-14.85,14.86] m on footprint axes (u at 23.4°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 115.0, dist 0.0 m, area 1285.8 m², sources ['OpenStreetMap']. score 115 point-in-footprint area 1286 name exact height 104.5m corroborates. Anchor = footprint ring vertex-mean (-95.98870424, 36.15222448), never the NRHP point [-95.98875341299998, 36.15222313800007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
