---
nrhp_ref: 76000565
name: U.S. Post Office
state: colorado
county: otero
city: La Junta
address: 4th and Colorado Ave.
gers_id: dfc0cba0-7460-4827-a1ea-32b24ae0b23d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.54282073333333
lat: 37.985209483333335
eave_height_m: 6.8
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000565
sculpt: sculpt.py
anchor:
  lon: -103.54282073333333
  lat: 37.985209483333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000062ff2be1bfe259c029290bba18fe42402d793c2dbfe259c0bee8e1ba18fe4240ce59fa2bbfe259c03cce7eee15fe42402336b3f1bbe259c0248cb0f215fe42408255f5f2bbe259c03b66eabf18fe42402fd0ffbcbae259c0d025c1c018fe424023af18bfbae259c05759805b1cfe42405ebef561bde259c0035b25581cfe42401cfd7964bde259c0ada6464321fe424045a79d50bee259c08427994121fe4240e6875b4fbee259c07f42870a1ffe4240b6fd86e4bfe259c0c00303081ffe424062ff2be1bfe259c029290bba18fe4240
  bbox:
  - -103.5429622
  - 37.9850443
  - -103.5426476
  - 37.9853901
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000565 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; red clay tile hip, stone base. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The La Junta Post Office is a two story (plus basement) building designed in a modified Spanish Colonial style. The upper two floor walls are stucco over brick resting on dressed stone base (in which are located basement windows) and the roofing is red clay barrel tile in a modified hip style (flat on top). The main (east) facade and small returns on the north and south have highly decorative carved stone window and door trim—all beatftifully executed! The later small brick addition to the rear (west) detracts only slightly from its genial excellent appearance. There is no story in the newspaper in connection with the picture. Although at first glance the building might seem typical of many, further investigation will reveal exceptional detailing, both in stone and iron, which coupled with its graceful proportions lift it far above the norm.

## Match decision

Chosen GERS `dfc0cba0-7460-4827-a1ea-32b24ae0b23d` v4, score 4.1, dist 35.9 m,
area 660 m², sources Microsoft ML Buildings. score 4.1 dist 35.9m area 660m2 margin 4.1; WEAK/assumptive match (nearest by far, next candidate 286.1m) flagged held-identity.
Anchor = footprint ring vertex-mean (-103.54282073333333, 37.985209483333335), never the NRHP point [-103.54335401099996, 37.985038802000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.3×21.8 m block on footprint axes
   (u at 90.2°, front at +v), hip roof per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; red clay tile hip, stone base.

Heights eave 6.8 m / total 13.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stucco walls [0.85, 0.78, 0.66, 1], roof [0.55, 0.25, 0.16, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 76000565 U.S. Post Office

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2/3.5/2.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: modified flat-top tile hip, wide eaves, roof tower and stone basement base missing; weak 35.9m identity match
footprintProblem: unsure-match
