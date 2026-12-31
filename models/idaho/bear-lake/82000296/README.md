---
nrhp_ref: '82000296'
name: Rich-Grandy Cabin
state: idaho
county: bear-lake
city: Paris
address: E. 2nd, South
gers_id: 52fc3e9c-6c66-4fa4-9c62-9112d7f1f935
overture_version: 1
status: finished
held_reason: null
lon: -111.400415
lat: 42.222926
eave_height_m: 2.9
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000296
sculpt: sculpt.py
anchor:
  lon: -111.400415
  lat: 42.222926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c07630629fd95bc0e412471e881c4540c07630629fd95bc0b45a608f891c45403673486aa1d95bc0b45a608f891c45403673486aa1d95bc0e412471e881c4540c07630629fd95bc0e412471e881c4540
  bbox:
  - -111.400477
  - 42.222904
  - -111.400353
  - 42.222948
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 82000296 — Rich-Grandy Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rich-Grandy cabin late 1880s E 2nd South: one-story gable frame cabin lateral ridge low proportions end chimneys hall-and-parlor profile, unusual openings pair sash centred facade single sash left main entry right eight-light door, unadorned plank frames, wide shiplap, two corbelled brick interior end chimneys, tiny gable knobs ridge ends. Photo from south.

## Match decision

Chosen 52fc3e9c v1 score38.0 dist2.0m area50m2 10.2x4.9m; lateral narrow plan converges with cabin profile.
Anchor = footprint ring vertex-mean (-111.400415, 42.222926), never the NRHP point
(-111.40037356699997, 42.22288635900003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 2.9 m / total 4.9 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.5, 0.42, 1], roof [0.45, 0.4, 0.35, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear openings plain; gable knobs as small finials only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000296

Scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Both gable ends carry invented sash windows not documented in text or photo.
footprintProblem: none

Lateral-ridge one-story cabin matches the photo: pair of sash approximately centred on the south facade, single sash left, entry right, wide shiplap texture, two corbelled brick end chimneys and tiny ridge knobs. Narrow 10.2x4.9 m footprint 2.0 m from the NRHP point converges with the cabin profile and no competing candidate is close. Roof pitch is slightly low but massing, features, materials and footprint are sound.
