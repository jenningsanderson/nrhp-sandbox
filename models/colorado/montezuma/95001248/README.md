---
nrhp_ref: 95001248
name: Ertel Funeral Home
state: colorado
county: montezuma
city: Cortez
address: 42 N. Market St.
gers_id: 6cc129d0-1a3e-40f5-9ef6-dc9718df8691
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.58481219999999
lat: 37.3494397
eave_height_m: 3.6
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001248
sculpt: sculpt.py
anchor:
  lon: -108.58481219999999
  lat: 37.3494397
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a59f70766b255bc082e2c798bbac4240f8df4a766c255bc082e2c798bbac4240e09d7c7a6c255bc08d28ed0dbeac4240fc1a498270255bc0bdac8905beac4240fc1a498270255bc03579ca6abaac42403f58c6866e255bc03579ca6abaac42403f58c6866e255bc072df6a9db8ac4240bcadf4da6c255bc072df6a9db8ac4240bcadf4da6c255bc096e99788b7ac4240bde13e726b255bc096e99788b7ac4240a59f70766b255bc082e2c798bbac4240
  bbox:
  - -108.584992
  - 37.349351
  - -108.584683
  - 37.34955
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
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

# 95001248 — Ertel Funeral Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; mission revival arched entry, tile roof. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The one-story building has textured, tan stucco walls that contrast with the red brick accents and red roof tile. Smooth stucco is shaped into lintels and lug sills that contain the multi-light windows. The irregularly shaped structure has multiple roof lines comprised of flat sections behind parapets, shed roof extensions and a gabled projection. The red ceramic Mission tile covers the sloped roofs and caps the parapet walls. The focal point of the building is the gabled projection which is reminiscent of a campanario. Flanked by a wrought iron railing, three steps lead to a platform and the slightly projecting gabled entrance bay.

## Match decision

Chosen GERS `6cc129d0-1a3e-40f5-9ef6-dc9718df8691` v3, score 39.0, dist 1.0 m,
area 420 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.0 dist 1.0m area 420m2 margin 11.7.
Anchor = footprint ring vertex-mean (-108.58481219999999, 37.3494397), never the NRHP point [-108.584881742, 37.34941929800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.8×18.4 m block on footprint axes
   (u at 0.3°, front at +v), hip roof, tower per nomination/photo.
2. Openings/features: 7 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; mission revival arched entry, tile roof.

Heights eave 3.6 m / total 9.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stucco walls [0.82, 0.74, 0.62, 1], roof [0.55, 0.3, 0.2, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 95001248 Ertel Funeral Home

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/2/3.5/4 = 2.80 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: irregular flat/shed/gabled Mission Revival rooflines collapsed into single large tile hip; campanario token
footprintProblem: none
