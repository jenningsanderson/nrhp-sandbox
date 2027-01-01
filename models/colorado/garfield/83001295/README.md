---
nrhp_ref: 83001295
name: Battlement Mesa Schoolhouse
state: colorado
county: garfield
city: Battlement Mesa
address: 7201 300 Rd.
gers_id: 1ca26e98-cd0d-4e7c-a666-72e9a0fefcb1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.02930479166668
lat: 39.43464948333334
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001295
sculpt: sculpt.py
anchor:
  lon: -108.02930479166668
  lat: 39.43464948333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006f0ad05be1015bc0dc357c66a4b7434069eed753e1015bc095ff7f52a3b7434063a131eee1015bc006459847a3b743403f2773e2e1015bc0a10f96b1a1b7434045741948e1015bc030ca7dbca1b743403f582140e1015bc0c619c39ca0b74340d5d8147edf015bc049caccbba0b74340f336db81df015bc08a439149a1b74340a7464321dd015bc09cae8273a1b74340d0dcf934dd015bc09a18dc20a4b74340e72cfd95df015bc088adeaf6a3b74340058bc399df015bc05ee68585a4b743406f0ad05be1015bc0dc357c66a4b74340
  bbox:
  - -108.0294147
  - 39.434589
  - -108.0291217
  - 39.4347083
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001295 — Battlement Mesa Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; bell tower with spire pole. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Description Condition excellent good X deteriorated fair unexposed ruins Check one X unaltered altered Check one X original site moved date Describe the present and original (if known) physical appearance The Battlement Mesa Schoolhaasa presently stands as a stone "T"-shaped structure with an attached front entry^ay (as the attached floor plan shows). The rear portion of the school is the original structure, constructed in 1897, with stone from a local quarry. An original photograph pictures this building with a hip roof, four windows on each side wall, two doors in front and two in the rear. The front portion of the building was constructed of stone from the same quarry ten years later, in 1907, also with a hip roof. The bell tower was relocated to rest on the gabled entry. Coal was stored under the west side of the front room for use in the school's two stoves.

## Match decision

Chosen GERS `1ca26e98-cd0d-4e7c-a666-72e9a0fefcb1` v1, score 120.0, dist 0.0 m,
area 250 m², sources OpenStreetMap. score 120.0 dist 0.0m area 250m2 margin 90.0.
Anchor = footprint ring vertex-mean (-108.02930479166668, 39.43464948333334), never the NRHP point [-108.02926278813483, 39.43468125042232].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.0×11.3 m block on footprint axes
   (u at 2.5°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; bell tower with spire pole.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 83001295 Battlement Mesa Schoolhouse

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3.5/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: T-plan with gabled entry bay and open bell tower/spire collapsed into single hip block with token tower
footprintProblem: none
