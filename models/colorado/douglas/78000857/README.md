---
nrhp_ref: 78000857
name: Indian Park School
state: colorado
county: douglas
city: Sedalia
address: 10 mi. (16 km) W of Sedalia on CO 67
gers_id: a3b6b265-8564-41dc-a078-6f33a4a84e17
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.08164239999999
lat: 39.380280875000004
eave_height_m: 3.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000857
sculpt: sculpt.py
anchor:
  lon: -105.08164239999999
  lat: 39.380280875000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005498adab38455ac09c9d561badb04340f547bd4c39455ac0a773ea6faeb04340716369963a455ac0ef6d9ffaacb04340d0b359f539455ac07957e2a6abb043405498adab38455ac09c9d561badb04340
  bbox:
  - -105.0817009
  - 39.3802384
  - -105.0815839
  - 39.3803234
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000857 — Indian Park School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; one-room school. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

TOWN STATE Denver Colorado DESCRIPTION CONDITION CHECK ONE CHECK ONE —EXCELLENT —DETERIORATED X.UNALTERED ^.ORIGINAL SITE JS3OOD _RUINS _ALTERED —MOVED —FAIR _UNEXPOSED DATE________ DESCRIBE THE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE The Indian Park School is a single story one room frame structure topped by a steep gabled roof. The windows throughout are rectangular 4x4 double hung set in a plain wooden frame. At times there were as many as twenty children attending school at Indian Park.„Children came to school from Pine Creek Store area (now known as Sprucewood Inn), roughly 3% miles southwest of the schoolhouse.

## Match decision

Chosen GERS `a3b6b265-8564-41dc-a078-6f33a4a84e17` v4, score 27.8, dist 12.2 m,
area 47 m², sources Microsoft ML Buildings. score 27.8 dist 12.2m area 47m2 margin 27.8.
Anchor = footprint ring vertex-mean (-105.08164239999999, 39.380280875000004), never the NRHP point [-105.08175823599998, 39.38015767300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.4×5.6 m block on footprint axes
   (u at 36.0°, front at +v), gable roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, chimney; one-room school.

Heights eave 3.6 m / total 5.5 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.6, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 78000857 Indian Park School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/2.5/2.5/3/4 = 3.10 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: steep gable present but openings sparse/oversize and entry shed missing
footprintProblem: none
