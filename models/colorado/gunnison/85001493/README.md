---
nrhp_ref: 85001493
name: Crystal Mill
state: colorado
county: gunnison
city: Crystal
address: Cty. Rd. 3, 7 mi. SE of Marble
gers_id: ddf6b345-ca10-42de-a9df-38acb5876dba
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.10443115000001
lat: 39.058960275000004
eave_height_m: 9.9
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001493
sculpt: sculpt.py
anchor:
  lon: -107.10443115000001
  lat: 39.058960275000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004dc92885afc65ac0054713398e87434094ba0963b0c65ac0c4e7f3f68c874340362ed27aaec65ac0903cc6cb89874340ef3cf19cadc65ac0665bbc0e8b8743404dc92885afc65ac0054713398e874340
  bbox:
  - -107.1045158
  - 39.0588927
  - -107.1043465
  - 39.0590278
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001493 — Crystal Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; mill tower over falls, modelled massing only. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Description___________________________ Condition __ excellent __ good __ fair XX deteriorated __ ruins __ unexposed Check one Check one __ unaltered XX altered XX^ original site __ moved date ____________________ Describe the present and original (if known) physical appearance The Crystal Mill is a log and frame structure built in 1892 originally as a powerhouse. The compressor house is hand peeled round log construction, V-notched at the corner joints. It is 20 ? by 50 f * with board and batten gabled ends. The south wall, only sections of which'remain, probably contained no openings The north wall has a window in the gable and an open portal into the gear house. The small one-story gear house is board and batten with gabled ends, the pitch of its roof matching that of the compressor house. The structure was once supported by the penstock posts on the water side and the bottom log of the compressor equipment house on the land side.

## Match decision

Chosen GERS `ddf6b345-ca10-42de-a9df-38acb5876dba` v4, score 26.8, dist 13.2 m,
area 92 m², sources Microsoft ML Buildings. score 26.8 dist 13.2m area 92m2 margin 26.8.
Anchor = footprint ring vertex-mean (-107.10443115000001, 39.058960275000004), never the NRHP point [-107.10447170499998, 39.05878785200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.7×6.2 m block on footprint axes
   (u at 133.3°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 4 front bays × 3 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; mill tower over falls, modelled massing only.

Heights eave 9.9 m / total 14.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.5, 0.42, 0.34, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 85001493 Crystal Mill

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2/1.5/3/3 = 2.30 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: log compressor house, gear house and penstock support over falls reduced to narrow three-story house block
footprintProblem: one-of-several
