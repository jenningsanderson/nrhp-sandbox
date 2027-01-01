---
nrhp_ref: 89000987
name: Parry, William D., House
state: colorado
county: gunnison
city: Marble
address: 115 Main St.
gers_id: a42a13f3-ec46-4ee7-803c-42566b42637e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.188996
lat: 39.0720246
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000987.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000987.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000987
sculpt: sculpt.py
anchor:
  lon: -107.188996
  lat: 39.0720246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001171732a19cc5ac025a71bcd368943408934e0e217cc5ac0c06be1c3368943408318e8da17cc5ac0c5da2967398943400b557b2219cc5ac02a166470398943401171732a19cc5ac025a71bcd36894340
  bbox:
  - -107.189036
  - 39.0719838
  - -107.188956
  - 39.0720654
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000987 — Parry, William D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; porch across front. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Parry house is a front-gabled, one-and-a-half story, vernacular, wood frame building. The front gable end has decorative wood shingles and a small, square window. The vergeboard on the front gable end is decorated with vertical wooden slats. The full-width, front, shed porch has chamfered post supports, a stickwork balustrade, a wooden porch floor, a porch frieze with wooden slats, and a small triangular-shaped pediment above the center bay. The building has a corrugated metal roof, with the remains of a brick chimney. Some of the secondary structures have stone foundations; others have no foundation.

## Match decision

Chosen GERS `a42a13f3-ec46-4ee7-803c-42566b42637e` v1, score 22.3, dist 17.7 m,
area 60 m², sources OpenStreetMap. score 22.3 dist 17.7m area 60m2 margin 19.3.
Anchor = footprint ring vertex-mean (-107.188996, 39.0720246), never the NRHP point [-107.18924051199997, 39.07200299400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.9×6.8 m block on footprint axes
   (u at 88.9°, front at +v), gable roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; porch across front.

Heights eave 3.6 m / total 5.9 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.88, 0.85, 0.78, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 89000987 Parry, William D., House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/2/2/3.5/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: full-width shed porch with pediment/balustrade absent; rectangular windows rendered arched
footprintProblem: none
