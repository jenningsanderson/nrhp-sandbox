---
nrhp_ref: 16000074
name: Western Hotel
state: colorado
county: garfield
city: Glenwood Springs
address: 716 Cooper Ave.
gers_id: 4296a366-7625-4f6d-a66b-ef118277cd3c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.32332963333333
lat: 39.54726026666667
eave_height_m: 14.9
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000074
sculpt: sculpt.py
anchor:
  lon: -107.32332963333333
  lat: 39.54726026666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000170fef39b0d45ac004ba40930ec64340eb6690ccb4d45ac0222f10a90ec64340afc10cd7b4d45ac0fb1d2f490ac64340caea0c42afd45ac00d2dfc2a0ac64340b8ad2d3cafd45ac0dc40cb040dc64340a0adde3cb0d45ac059bed3090dc64340170fef39b0d45ac004ba40930ec64340
  bbox:
  - -107.3235376
  - 39.5471853
  - -107.3231955
  - 39.5473224
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000074 — Western Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized). No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

Indicate whether the property has historic integrity.) ______________________________________________________________________ Summary Paragraph The two-story brick Western Hotel was constructed in four phases with the first story of the original brick section constructed circa 1887 and occupied by a restaurant. The middle two-story brick section was constructed between 1904 and 1907. Between 1907 and 1912 the owner had a second story added onto the circa-1887 one-story section creating a Late 19th and Early 20th Century Revival style building. Circa 1945 the owner constructed a two-story rear addition. The Hotel Denver occupies the south side of 7th Street and its circa-1980s addition sits north of the Western Hotel, separated only by a concrete-paved alley, which runs in an east/west direction. Abutting the Western Hotel on the south is another two-story brick commercial building also constructed between 1904 and 1907 in the same architectural style.

## Match decision

Chosen GERS `4296a366-7625-4f6d-a66b-ef118277cd3c` v1, score 39.6, dist 0.4 m,
area 407 m², sources OpenStreetMap. score 39.6 dist 0.4m area 407m2 margin 1.8.
Anchor = footprint ring vertex-mean (-107.32332963333333, 39.54726026666667), never the NRHP point [-107.32325159599998, 39.54730071000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.4×14.4 m block on footprint axes
   (u at 179.2°, front at +v), flat roof per nomination/photo.
2. Openings/features: 8 front bays × 4 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; .

Heights eave 14.9 m / total 15.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.52, 0.28, 0.21, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 16000074 Western Hotel

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/2/3/4 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: two-story hotel modelled four stories at 14.9m eave
footprintProblem: none
