---
nrhp_ref: 96000201
name: Dumont School
state: colorado
county: clear-creek
city: Dumont
address: 150 Co. Rd. 260
gers_id: 37780e53-67e8-447e-b2e1-0a3b776f9708
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.60413861666666
lat: 39.765617166666665
eave_height_m: 3.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000201
sculpt: sculpt.py
anchor:
  lon: -105.60413861666666
  lat: 39.765617166666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000021600894a8665ac0f908466f02e24340cc9df419ab665ac0e17ec00303e24340e469f981ab665ac0ef9a4649fee14340ccfcb49baa665ac066b73b10fee1434020e4068daa665ac0787e5182fee1434086f766e5a8665ac019ece126fee1434021600894a8665ac0f908466f02e24340
  bbox:
  - -105.604218
  - 39.7655659
  - -105.6040392
  - 39.765717
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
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

# 96000201 — Dumont School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; school bell tower. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The light tan brick, one story school building is a t-shaped plan with hipped roof and a two-story entry bell tower with pyramidal roof. The tall narrow windows have brick sills and are topped by half-round triple rowlock arches. The roof eaves are decorated by brackets and a single, hipped roof dormer occupies the east elevation. Dumont School faces to the north and sits back approximately 35 feet from Clear Creek County Road 260. School Building The schoolhouse is constructed of light tan brick on a concrete foundation. A hipped roof storage addition is attached to the southwest corner of the building.

## Match decision

Chosen GERS `37780e53-67e8-447e-b2e1-0a3b776f9708` v2, score 59.0, dist 1.3 m,
area 204 m², sources OpenStreetMap, Microsoft ML Buildings. score 59.0 dist 1.3m area 204m2 margin 30.6.
Anchor = footprint ring vertex-mean (-105.60413861666666, 39.765617166666665), never the NRHP point [-105.60403507699999, 39.765621933000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.6×13.1 m block on footprint axes
   (u at 82.4°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 4 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney, dormers; school bell tower.

Heights eave 3.6 m / total 8.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.85, 0.8, 0.7, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 96000201 Dumont School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2.5/2/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: T-plan hipped roof and two-story pyramidal bell tower in tan brick rendered as gable wood block with token tower
footprintProblem: none
