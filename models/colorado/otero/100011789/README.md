---
nrhp_ref: 100011789
name: United Methodist Church of La Junta
state: colorado
county: otero
city: La Junta
address: 601 San Juan Ave
gers_id: 0e9a4fa6-f54f-4107-bf82-87341a350815
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.54535143333334
lat: 37.98259876666667
eave_height_m: 3.6
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011789
sculpt: sculpt.py
anchor:
  lon: -103.54535143333334
  lat: 37.98259876666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b4064a65e5e259c05b11eb43cdfd4240b8dfebb5eae259c0507dd6ebccfd424011b5238beae259c0c4acbc89c6fd4240301f5a75e7e259c0d012bfbdc6fd4240fb67bc63e7e259c030dfb023c4fd4240d0807a33eae259c0a2f6b6f4c3fd424094ade419eae259c0aa21bb1cc0fd4240620e27d5e3e259c0eb6c6d86c0fd4240b5238beae3e259c0251d8aa7c3fd4240f0f384cae4e259c0aea47098c3fd424038e801e2e4e259c05f29cb10c7fd4240a39b583be5e259c04deceb0ac7fd4240b4064a65e5e259c05b11eb43cdfd4240
  bbox:
  - -103.5455756
  - 37.9824253
  - -103.5451558
  - 37.9828267
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 1.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011789 — United Methodist Church of La Junta

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence none digitized. No judge scores claimed; awaiting independent judge.

## Evidence (none digitized; Section 7 read where digitized, photo sheet viewed where digitized)

No digitized nomination text retrieved; form inferred from building type (United Methodist Church of La Junta), footprint 38.0x30.7m and photo sheet where available. Inference flagged.

## Match decision

Chosen GERS `0e9a4fa6-f54f-4107-bf82-87341a350815` v4, score 90.0, dist 0.0 m,
area 1166 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 1166m2 margin 75.3.
Anchor = footprint ring vertex-mean (-103.54535143333334, 37.98259876666667), never the NRHP point [-103.54538299999996, 37.98264000000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.0×30.7 m block on footprint axes
   (u at 92.4°, front at +v), gable roof per nomination/photo.
2. Openings/features: 9 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; .

Heights eave 3.6 m / total 14.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.86, 0.82, 0.74, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 100011789 United Methodist Church of La Junta

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/1.5/3/2.5 = 2.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: no digitized evidence; oversize complex footprint with 14m steep roof dwarfing 3.6m walls and detached cross
footprintProblem: too-big
