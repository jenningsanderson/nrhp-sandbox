---
nrhp_ref: 97000593
name: Sumers Lodge
state: colorado
county: garfield
city: Glenwood Springs
address: 1200 Mountain Dr.
gers_id: 0d19206c-d069-4917-b77b-a4cf68016636
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.31499668333333
lat: 39.51338335
eave_height_m: 6.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000593
sculpt: sculpt.py
anchor:
  lon: -107.31499668333333
  lat: 39.51338335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000086f766e528d45ac019e25817b7c143409c476a462bd45ac0f13ad164b5c143400e1df11a2ad45ac0586e0e7cb1c1434076c6f7c525d45ac02de3f093b4c14340398e69b727d45ac02927350fbbc14340f134f4aa29d45ac01219b1aab9c1434086f766e528d45ac019e25817b7c14340
  bbox:
  - -107.3151413
  - 39.5132289
  - -107.3148055
  - 39.5135211
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000593 — Sumers Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; long lodge, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Begun in 1935, and completed in 1937, the residence reflects the vision of the "Log Cabin Architect," Chilson Aldrich. Designed by Aldrich, in conjunction with his association with Page & Hill Company, manufacturer of log homes, Sumers Lodge conforms to the ideals set forth in Aldrich's 1928 book, The Real Log Cabin. The rear-facing L plan includes a finished basement and approximately 7,000 to 8,000 square feet of living area. The low pitched roof, with deep, open eaves is cross-gabled. The main ridge log, running east and west, is part of a system of common purlins supported by an interior "W" truss system. This truss system is visible in the lodge's open, two-story great room.

## Match decision

Chosen GERS `0d19206c-d069-4917-b77b-a4cf68016636` v2, score 54.6, dist 10.4 m,
area 474 m², sources OpenStreetMap, Microsoft ML Buildings. score 54.6 dist 10.4m area 474m2 margin 54.6.
Anchor = footprint ring vertex-mean (-107.31499668333333, 39.51338335), never the NRHP point [-107.31521769899996, 39.513421245000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.4×22.1 m block on footprint axes
   (u at 114.9°, front at +v), hip roof per nomination/photo.
2. Openings/features: 6 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; long lodge, porch.

Heights eave 6.8 m / total 13.2 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood/stone walls [0.7, 0.62, 0.5, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 97000593 Sumers Lodge

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/3/2/2/4 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: low-pitch cross-gabled log lodge with deep eaves rendered as steep pale hip block
footprintProblem: none
