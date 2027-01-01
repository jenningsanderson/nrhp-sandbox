---
nrhp_ref: 89002378
name: Lett Hotel
state: colorado
county: yuma
city: Yuma
address: 204 S. Ash
gers_id: f4899dea-8910-422f-89e6-b95cbb54bc91
overture_version: 4
status: finished
held_reason: null
lon: -102.72565305714285
lat: 40.1240584
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002378
sculpt: sculpt.py
anchor:
  lon: -102.72565305714285
  lat: 40.1240584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000efc517ed71ae59c0c94164ecdf0f4440330c699e6dae59c046bf6cf1df0f44405d8b16a06dae59c0b0c513e6e20f44408451a45673ae59c09e8834e0e20f4440ef91cd5573ae59c0995b6b39e10f4440ba2583ed71ae59c0c2da183be10f4440efc517ed71ae59c0c94164ecdf0f4440
  bbox:
  - -102.7257897
  - 40.1240211
  - -102.7254406
  - 40.1241119
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002378 — Lett Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2-story hipped-roof frame clapboard hotel rectangular 2400sqft/floor, long wraparound porch east+north shed roof Tuscan columns wood floor/steps brick piers, tall narrow 1/1 windows brown trim cornices, central door sidelights. Photo1 viewed.

## Match decision

Chosen GERS `f4899dea-8910-422f-89e6-b95cbb54bc91` v4, candidate #0, score 39.2, dist 0.8 m,
area 265.5 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 0.8m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.72565305714285, 40.1240584), never the NRHP point [-102.72543121599995, 40.12406782100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0×10.7 m block on footprint axes (u at 178.4°,
   front at +v), hip roof, eave 7.2 m / total 9.4 m.
2. Openings/features: 5 front bays, 2 floor(s), rect windows, central door;
   features: porch,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.9, 0.87, 0.8, 1] roof [0.35, 0.32, 0.3, 1],
   texture wood. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 89002378 Lett Hotel

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 4, openings/bays 3.5, features 3.5, materials/color 4, footprint fit 4 (mean 3.80)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: wraparound porch columns/steps simplified and brown trim/cornices weak; hipped 2-story frame massing and porch rhythm match photo
footprintProblem: none
