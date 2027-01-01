---
nrhp_ref: 74000578
name: Kinner, John, House
state: colorado
county: douglas
city: Sedalia
address: 6694 Perry Park Rd.
gers_id: 686d5889-5da4-4f5f-869d-4102a1d58d63
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.9575870125
lat: 39.2718335625
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000578
sculpt: sculpt.py
anchor:
  lon: -104.9575870125
  lat: 39.2718335625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ed9bfbab473d5ac0d88ef348cda24340fecf06054a3d5ac09da4541dcda24340d45059034a3d5ac026fe28eacca243408757edf5493d5ac05688fd54cba24340ce1d58e9493d5ac069cb14cec9a2434028c819d4483d5ac05dc136e2c9a24340a54522d9483d5ac08c2b2e8ecaa243402f466e97473d5ac0d41faba5caa24340ed9bfbab473d5ac0d88ef348cda24340
  bbox:
  - -104.9576428
  - 39.2717836
  - -104.9574946
  - 39.2718898
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000578 — Kinner, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; stone house cross gables. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The Kinner House, with its truncated hip gabled roof, and the rectangular, two-storey floor plan has a single-storey wing to the rear. The stone is set in rubble squared fashion and has a natural finish. Five bays are featured on the main facade, all are high and narrow, an influence of Kinner's Germany. The four windows are flat topped and sport shaped wooden lintels, recessed within a surrounding of twin, arched radiating voussoirs while the side surroundings are plain and wooden. Rock-faced stone lugsills complete the window sets; the windows themselves are single sashed and double hung. A single stone stop rises to the centrally located doorway which is constructed in a manner (as -xlo the brass hinges and knob) it is of single leaf construction with two decorative panels and a large transom with rounded top corners.

## Match decision

Chosen GERS `686d5889-5da4-4f5f-869d-4102a1d58d63` v2, score 28.4, dist 11.6 m,
area 124 m², sources Esri Community Maps, Microsoft ML Buildings. score 28.4 dist 11.6m area 124m2 margin 28.4.
Anchor = footprint ring vertex-mean (-104.9575870125, 39.2718335625), never the NRHP point [-104.95753011399995, 39.27168649300006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.6×11.7 m block on footprint axes
   (u at 92.7°, front at +v), gable roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; stone house cross gables.

Heights eave 3.6 m / total 7.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.52, 0.44, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 74000578 Kinner, John, House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2/2/3.5/4 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: two-story five-bay truncated-hip stone house modelled one story with plain gable and arched openings
footprintProblem: none
