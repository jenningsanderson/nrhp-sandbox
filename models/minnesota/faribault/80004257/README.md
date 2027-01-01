---
nrhp_ref: '80004257'
name: Church of the Good Shepherd--Episcopal
state: minnesota
county: faribault
city: Blue Earth
address: Moore and 8th Sts.
gers_id: b4fe82a7-32f0-4b83-9dfe-bba27dfa6cf4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.10057584
lat: 43.63678669
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004257
sculpt: sculpt.py
anchor:
  lon: -94.10057584
  lat: 43.63678669
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000feeceda6d8657c0abf8d04f82d14540e06932e36d8657c0d4cd6a2684d145404a5c6cff6f8657c0e0d7481284d145406dbf21f96f8657c0cfceb3a382d14540316dee9e728657c0f31a608b82d145404293c492728657c04db450d77fd14540216d2ddd6e8657c0b9228cfa7fd14540e5c7a9e76e8657c0b1fdbf4582d145400feeceda6d8657c0abf8d04f82d14540
  bbox:
  - -94.1007459
  - 43.6367139
  - -94.100455
  - 43.6368454
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004257 — Church of the Good Shepherd--Episcopal

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1872 Gothic Revival wood frame, grey board-and-batten, limestone foundation, steep gable wood-shingle roof, 4 engaged buttresses each long side, 4 stained-glass lancets each side, buttressed bell tower at right angle with lancets and 4 louvered spire dormers, 1905 guild hall gable addition, gabled vestibule with circular window. Photo SE perspective viewed.

## Match decision

Chosen GERS `b4fe82a7-32f0-4b83-9dfe-bba27dfa6cf4` v2, score 21.9, dist 18.1 m,
area 224.9 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 18.1m score21.9 area225m2 (church+guild hall L), assumptive identity_held; next 160m2 at 24m.
Anchor = footprint ring vertex-mean (-94.10057584, 43.63678669), never the NRHP point [-94.10035227099996, 43.63660676500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.5×14.0 m frame (u at 2°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 4.2 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004257 (mn20j, independent judge, not sculptor)

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: four engaged buttresses and four lancets per long side are not legible; openings sparse/low
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Steep gable, bell tower with pyramidal cap, vestibule and guild-hall massing are recognisable and grey board siding is right, but buttress rhythm, stained-glass lancets, circular vestibule window and louvered spire dormers are token/absent. Assumptive nearest match 18.1m/225m2, identity_held.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
