---
nrhp_ref: 787184
name: Canyon (Canon) Creek School, District No. 32
state: colorado
county: garfield
city: Glenwood Springs
address: 0566 Cty Rd. 137
gers_id: b0464d29-5268-46d0-b8d8-7fd167b1e60d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.4490325
lat: 39.58166175
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001360
sculpt: sculpt.py
anchor:
  lon: -107.4490325
  lat: 39.58166175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009fad8383bddc5ac0a6d6fb8d76ca434052103cbebddc5ac00d6c956071ca43400b7e1b62bcdc5ac0fc00a43671ca4340581b6327bcdc5ac064e76d6c76ca43409fad8383bddc5ac0a6d6fb8d76ca4340
  bbox:
  - -107.449081
  - 39.58158
  - -107.448984
  - 39.581743
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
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

# 03001360 — Canyon (Canon) Creek School, District No. 32

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; bell cupola, entry porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The Schoolhouse is a one-story front-gabled building with a rectangular plan, which sits atop a stone foundation parged with concrete in places. A hipped roof bell tower, with original bell, sits along the roofline towards the front. Slatted wood vents make up the four sides of the bell tower, enclosing the bell. A brick chimney is located on the west slope of the roof, adjacent to the bell tower. A second brick chimney stands along the eastern exterior wall, just north of the door. Brick-stamped metal panels over wood siding make up the exterior walls.

## Match decision

Chosen GERS `b0464d29-5268-46d0-b8d8-7fd167b1e60d` v2, score 27.8, dist 12.2 m,
area 126 m², sources OpenStreetMap, Microsoft ML Buildings. score 27.8 dist 12.2m area 126m2 margin 27.8.
Anchor = footprint ring vertex-mean (-107.4490325, 39.58166175), never the NRHP point [-107.44900422299997, 39.581850072000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.6×7.1 m block on footprint axes
   (u at 86.1°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 5 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; bell cupola, entry porch.

Heights eave 3.6 m / total 7.8 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.35, 0.22, 0.16, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 03001360 Canyon (Canon) Creek School, District No. 32

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2/2/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: hipped bell tower and entry porch missing; dark brick-stamped metal walls read pale
footprintProblem: none
