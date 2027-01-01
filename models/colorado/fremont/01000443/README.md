---
nrhp_ref: 262435
name: Deputy Warden's House
state: colorado
county: fremont
city: Canon City
address: 105 Main
gers_id: 6a92377d-1660-4b8f-8ca9-721d07ec10ee
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.24637982142858
lat: 38.43818867142857
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000443
sculpt: sculpt.py
anchor:
  lon: -105.24637982142858
  lat: 38.43818867142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000018833ddcc44f5ac0a0fd481119384340772cb649c54f5ac016b8e11c1a384340caf6c6b5c64f5ac005af4cae1838434071804f62c64f5ac0bed474e217384340945632b6c64f5ac0063fbb8d17384340363d2828c54f5ac0c6a354c21338434095d233bdc44f5ac0316eb42d14384340303bd56bc44f5ac06711e56613384340d899e72dc34f5ac0ea3180a614384340964b998ac34f5ac0e340fe881538434037fe4465c34f5ac00deebdae153843406c87d052c34f5ac02a919fe8153843404f290a4fc34f5ac06cae3f2e1638434095a42199c44f5ac0b89b3b551938434018833ddcc44f5ac0a0fd481119384340
  bbox:
  - -105.2465034
  - 38.4380921
  - -105.2462878
  - 38.4382969
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 1.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000443 — Deputy Warden's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; house with round tower, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

There is a low stone wall of quarry faced ashlar on the east and a concrete driveway immediately behind the building on the north. The imposing stone wall of the prison, four-foot thick reaching 20 feet in height and capped with barbed wire, marks the western edge of the property. A stone walkway, sunken into the lawn and almost obscured from view, meanders along the east side of the house. A brick-lined furrow (only a few inches wide and deep), which once served for irrigation, encircles the house. The two-story Queen Anne home has an irregular plan and its asymmetrical fa9ade is marked with an oriel window and a tall, oversized, round tower with a domed roof. There is a beveled bay window and an enclosed flat roof porch on the east side.

## Match decision

Chosen GERS `6a92377d-1660-4b8f-8ca9-721d07ec10ee` v2, score 38.2, dist 1.8 m,
area 245 m², sources OpenStreetMap, Microsoft ML Buildings. score 38.2 dist 1.8m area 245m2 margin 24.4.
Anchor = footprint ring vertex-mean (-105.24637982142858, 38.43818867142857), never the NRHP point [-105.24643666099996, 38.438306331000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4×12.0 m block on footprint axes
   (u at 122.8°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; house with round tower, porch.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stucco walls [0.8, 0.72, 0.6, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 01000443 Deputy Warden's House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/1.5/3/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: tall oversized round tower with domed roof and oriel/bay windows absent
footprintProblem: none
