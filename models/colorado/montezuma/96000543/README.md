---
nrhp_ref: 96000543
name: Lebanon School
state: colorado
county: montezuma
city: Dolores
address: 24925 Co. Rd. T
gers_id: 3c0ffc2d-d67d-4d64-96ac-b4f2526bb8fd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.5921329
lat: 37.4578707
eave_height_m: 3.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000543
sculpt: sculpt.py
anchor:
  lon: -108.5921329
  lat: 37.4578707
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003ef3284be3255bc0a042644799ba42400f6f8c53e3255bc0f10005cd9dba42401e3e9fb7e7255bc050093ebc9dba42404ec23bafe7255bc0ff4a9d3699ba42403ef3284be3255bc0a042644799ba4240
  bbox:
  - -108.5922679
  - 37.4578007
  - -108.5919979
  - 37.4579407
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000543 — Lebanon School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; school, cupola. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The site consists of the south facing 1907 schoolhouse with its 1916 addition, a small teacherage to the northeast, a modern storage shed directly north of the school, a historic woodshed to the northwest, and a modern two-car garage to the southwest. The schoolhouse is a rectangular plan, horizontal wood-sided building on a sandstone foundation with intersecting gable and hip roof, a pair of classical porticos, and a hipped roof cupola. The squared portico columns of the main entry, the large paired windows with transoms, and the pedimented gable with roundel provides this rural schoolhouse with the appearance of a classical temple. The northwest corner of the school is supported by a concrete foundation. The pedimented gable end contains a roundel and an open cupola, with a large school bell, occupies the gable ridge. The cupola has flared shingle sides and squared corner columns which support a hip roof with a tall slender finial.

## Match decision

Chosen GERS `3c0ffc2d-d67d-4d64-96ac-b4f2526bb8fd` v1, score 90.0, dist 0.0 m,
area 364 m², sources OpenStreetMap. score 90.0 dist 0.0m area 364m2 margin 69.6.
Anchor = footprint ring vertex-mean (-108.5921329, 37.4578707), never the NRHP point [-108.59213496199999, 37.45788913000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.7×15.3 m block on footprint axes
   (u at 0.5°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 7 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; school, cupola.

Heights eave 3.6 m / total 8.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stucco/brick walls [0.75, 0.68, 0.55, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 96000543 Lebanon School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2.5/2.5/3.5 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: intersecting gable/hip roof, classical porticos and open cupola barely read; wood siding given stucco palette
footprintProblem: none
