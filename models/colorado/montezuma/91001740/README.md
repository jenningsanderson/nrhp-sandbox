---
nrhp_ref: 91001740
name: Mancos High School
state: colorado
county: montezuma
city: Mancos
address: 350 Grand Ave.
gers_id: f4c6705c-1f00-4768-84a5-8f8baa5f2749
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.292835375
lat: 37.34551125
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001740
sculpt: sculpt.py
anchor:
  lon: -108.292835375
  lat: 37.34551125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000005c1e3dbbb125bc00b0bee073cac4240ebe2361ac0125bc0ac02b5183cac4240bb5e9a22c0125bc0ae9e93de37ac42402e20b41ebe125bc0ae9e93de37ac42402e20b41ebe125bc0b91803eb38ac4240ab5b3d27bd125bc0b91803eb38ac4240ab5b3d27bd125bc0950ed6ff39ac4240ed7e15e0bb125bc0950ed6ff39ac424005c1e3dbbb125bc00b0bee073cac4240
  bbox:
  - -108.292977
  - 37.345455
  - -108.292716
  - 37.345584
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001740 — Mancos High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; central tower/cupola. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The roof is 4-12 pitch, hip style with boxed eaves. On the roof at the front of the building is a bell tower that is pyramid shape with openings on all sides containing the bell from the old schoolhouse. There is one interior brick chimney on the east side of the roof. The center key stone has the date 1909 cut into it. The ceilings have been lowered to nine feet to allow new wiring and plumbing to be installed above. When the new high school was constructed in 1909, the building measured 36 x 86 feet and was two stories high with a basement.

## Match decision

Chosen GERS `f4c6705c-1f00-4768-84a5-8f8baa5f2749` v3, score 90.0, dist 0.0 m,
area 258 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 258m2 margin 64.4.
Anchor = footprint ring vertex-mean (-108.292835375, 37.34551125), never the NRHP point [-108.29288850299997, 37.34552736000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4×12.7 m block on footprint axes
   (u at 179.4°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; central tower/cupola.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.62, 0.52, 0.42, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 91001740 Mancos High School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/3/4.5 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: pyramidal open bell tower reduced to dormer blob; basement and stone texture missing
footprintProblem: none
