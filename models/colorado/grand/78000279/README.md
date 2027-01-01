---
nrhp_ref: 78000279
name: Shadow Mountain Lookout
state: colorado
county: grand
city: Grand Lake
address: SE of Grand Lake in Rocky Mountain National Park
gers_id: d156a86d-7c3e-45cb-bc5b-d4ca2f16664a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.81485755
lat: 40.23037415
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000279
sculpt: sculpt.py
anchor:
  lon: -105.81485755
  lat: 40.23037415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008748f20126745ac03e9d86037c1d44409369d9ff25745ac0c04758af7d1d4440d4c8f84127745ac0c67a59c97d1d444022ab5b3d27745ac043d0871d7c1d44408748f20126745ac03e9d86037c1d4440
  bbox:
  - -105.8148961
  - 40.2303471
  - -105.8148193
  - 40.2304012
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 1.5
  - 3.5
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

# 78000279 — Shadow Mountain Lookout

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; stone lookout tower, cab + balcony. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The fire detection tower, which rests on a concrete foundation, has two lower stories of uncoursed rubblestone and an upper story of frame construction. The interior has a flagstone floor and a redwood water storage tank. The floor is supported by log floor joists, which are exposed on the lookout's exterior and run on a north-south axis. The observation room is encircled by a plank balcony that has log balusters and railing, and is supported by log trusses. The stairway's handrail, balusters, and stringer are of log construction. Construction of the Shadow Mountain Lookout, like all fire detection towers, was a difficult task.

## Match decision

Chosen GERS `d156a86d-7c3e-45cb-bc5b-d4ca2f16664a` v1, score 19.1, dist 20.9 m,
area 37 m², sources Esri Community Maps. score 19.1 dist 20.9m area 37m2 margin 19.1.
Anchor = footprint ring vertex-mean (-105.81485755, 40.23037415), never the NRHP point [-105.81491078099998, 40.230589000000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.6×5.5 m block on footprint axes
   (u at 177.0°, front at +v), flat roof, tower per nomination/photo.
2. Openings/features: 2 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; stone lookout tower, cab + balcony.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.58, 0.52, 0.45, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 78000279 Shadow Mountain Lookout

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2.5/1.5/3.5/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: glazed observation cab and encircling log balcony missing under dark cap mass
footprintProblem: none
