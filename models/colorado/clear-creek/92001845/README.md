---
nrhp_ref: 92001845
name: Mint Saloon
state: colorado
county: clear-creek
city: Empire
address: 13 E. Park Ave. (US 40)
gers_id: 803ff656-3d68-4e34-b97e-7b63fdd16149
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.68260186666667
lat: 39.76115483333333
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001845.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001845.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001845
sculpt: sculpt.py
anchor:
  lon: -105.68260186666667
  lat: 39.76115483333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e1deeb5ab16b5ac00432e0d16be14340ca49cdc3ae6b5ac0e175a2c96ae1434083103576ae6b5ac05111a7936ce1434023d4b1efaf6b5ac06306cf296de14340d034176eaf6b5ac085460b2b70e143404606b98bb06b5ac0970d219d70e14340e1deeb5ab16b5ac00432e0d16be14340
  bbox:
  - -105.6826999
  - 39.7610714
  - -105.6825233
  - 39.7612492
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001845 — Mint Saloon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; false front saloon, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The building is one story faced with clapboard on the front and rear and stamped metal on the east side. It has a rectangular plan, flat roof and false front on the south facade. The building measures approximately 17 by 48 feet on a 36 by 120 foot lot. It is similar in design to the two story, false front, clapboard buildings on either side. large rectangular transom above and a narrow display window set in the recess at an angle between the large display window and the doors. The east side of the building is covered by tin stamped with a brick design.

## Match decision

Chosen GERS `803ff656-3d68-4e34-b97e-7b63fdd16149` v2, score 38.3, dist 1.7 m,
area 151 m², sources OpenStreetMap, Microsoft ML Buildings. score 38.3 dist 1.7m area 151m2 margin 4.7.
Anchor = footprint ring vertex-mean (-105.68260186666667, 39.76115483333333), never the NRHP point [-105.68256649699998, 39.76122228200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.4×11.2 m block on footprint axes
   (u at 75.4°, front at +v), flat roof per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch; false front saloon, porch.

Heights eave 3.6 m / total 4.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.7, 0.6, 0.48, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 92001845 Mint Saloon

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/2/3/2.5 = 2.50 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 17x48ft false-front saloon with porch modelled as square flat block on double footprint
footprintProblem: too-big
