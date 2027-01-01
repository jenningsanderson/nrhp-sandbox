---
nrhp_ref: 89000988
name: Marble Town Hall
state: colorado
county: gunnison
city: Marble
address: 407 Main St.
gers_id: fceb5729-e382-4028-86d0-e3fcd1449880
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.192319725
lat: 39.0720393
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000988
sculpt: sculpt.py
anchor:
  lon: -107.192319725
  lat: 39.0720393
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f0294a534ecc5ac0d6fd63213a894340c57652ba4fcc5ac06b8f28fe3989434042c6489b4fcc5ac0028981093789434037d9ab344ecc5ac06df7bc2c37894340f0294a534ecc5ac0d6fd63213a894340
  bbox:
  - -107.1923662
  - 39.0719921
  - -107.1922733
  - 39.0720865
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000988 — Marble Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; gambrel/gable town hall, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The most distinctive architectural feature of a large Colorado-Yule Marble Company cottage is its gambrel roof line. The large cottages have either a front or side gambrel roof, and the Marble Town Hall is representative of the frontgambrel subtype. Typical of the large cottages, the Marble Town Hall is a one and one-half story, wood-frame building with wood siding. The gambrel roof features overhanging eaves and exposed rafter beams. The building has an inset, full-width, open, front porch with post supports and a wooden balustrade. The front gambrel end is sided with square cut shingles, and has a small, four and four, casement-style window.

## Match decision

Chosen GERS `fceb5729-e382-4028-86d0-e3fcd1449880` v1, score 28.5, dist 11.5 m,
area 74 m², sources OpenStreetMap. score 28.5 dist 11.5m area 74m2 margin 8.0.
Anchor = footprint ring vertex-mean (-107.192319725, 39.0720393), never the NRHP point [-107.19247496299994, 39.07194220400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×7.4 m block on footprint axes
   (u at 93.6°, front at +v), gambrel roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; gambrel/gable town hall, porch.

Heights eave 3.6 m / total 6.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.88, 0.85, 0.78, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 89000988 Marble Town Hall

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2/1.5/3.5/4 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: front gambrel roof rendered as hip and inset full-width porch absent
footprintProblem: none
