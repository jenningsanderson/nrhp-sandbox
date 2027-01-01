---
nrhp_ref: 99000265
name: Colorado Women's Prison
state: colorado
county: fremont
city: Canon City
address: 201 N. 1st St.
gers_id: 750fb361-7adc-4986-9162-1686d1d730f1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.247077625
lat: 38.439254725
eave_height_m: 6.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000265
sculpt: sculpt.py
anchor:
  lon: -105.247077625
  lat: 38.439254725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000195ea4abcf4f5ac0010d8002393843403bfa04f5d24f5ac044c93f8e41384340c3eee0ccd44f5ac0929ad1ea3f384340ada7b118d04f5ac0b63f619a33384340a84cd64dce4f5ac00866964e353843406d794034ce4f5ac01322855737384340d26f5f07ce4f5ac0ba4c4d8237384340e4c0abe5ce4f5ac0d16e3ebf39384340195ea4abcf4f5ac0010d800239384340
  bbox:
  - -105.2473633
  - 38.4390748
  - -105.24695
  - 38.4395006
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000265 — Colorado Women's Prison

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; prison block, exterior stair. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Stone walls mark the perimeter of the property. On the west is the 20-foot high stone wall built in 1895 that forms the eastern boundary of the Penitentiary. Guard Tower #6 rises above this wall at the southwest corner. These lower walls consist of rough-cut, irregularly coursed stone capped with concrete and topped with a chain link fence. Two large (four-foot square and twenty-two feet high) gate posts mark an oblique entrance at the southeast corner of the yard. The north pillar has a cast concrete plaque reading "Erected 1935, Roy Best, Warden." The southern wall is broken by two other entrances~an original wire gate near the foot of Tower #6 and a steel turnstile gate midway.

## Match decision

Chosen GERS `750fb361-7adc-4986-9162-1686d1d730f1` v2, score 90.0, dist 0.0 m,
area 603 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 dist 0.0m area 603m2 margin 86.5.
Anchor = footprint ring vertex-mean (-105.247077625, 38.439254725), never the NRHP point [-105.24712751399994, 38.43929621900003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.4×14.2 m block on footprint axes
   (u at 121.1°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; prison block, exterior stair.

Heights eave 6.8 m / total 11.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette concrete/brick walls [0.7, 0.6, 0.5, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 99000265 Colorado Women's Prison

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: exterior entrance stair and low roofline missing under steep plain gable
footprintProblem: none
