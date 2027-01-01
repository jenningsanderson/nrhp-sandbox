---
nrhp_ref: '80004265'
name: Dunn, Andrew C., House
state: minnesota
county: faribault
city: Winnebago
address: 133 S. Main St.
gers_id: 0e9d26db-cbeb-4969-af36-a0a71b11af6f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.16634185
lat: 43.76591342
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004265
sculpt: sculpt.py
anchor:
  lon: -94.16634185
  lat: 43.76591342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000dcab45faa38a57c0e2033bfe0be245404df15defa38a57c070cc576e0ee24540875c5fdaa68a57c09f7e068a0ee24540753689e6a68a57c0f41208e00be2454028b682a6a58a57c0d09849d40be24540585128b0a58a57c0ef5b08cd09e2454010296101a78a57c0a8959dd909e245405101e610a78a57c0eb06657506e2454004c35ecda68a57c02cc8e07206e24540e05fa9d3a68a57c0c8ee022505e24540e7b287aca48a57c0d4f8e01005e24540a0d513a7a48a57c0329fbd4406e24540a062e64ca48a57c0dfa0624106e245405f8a613da48a57c0c5ae48a709e245409a498a7ea38a57c01fb292a009e245400c8fa273a38a57c0658632f90be24540dcab45faa38a57c0e2033bfe0be24540
  bbox:
  - -94.1664469
  - 43.7657796
  - -94.1662263
  - 43.7660687
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004265 — Dunn, Andrew C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1901 1.5/2-storey Queen Anne/Classical clapboard, limestone foundation, irregular plan complex hip/gable, wraparound porch Corinthian columns swags/spindlework, Palladian window principal gable, eyebrow window east gable, 1948 greenhouse/sales addition rear. Photo north viewed.

## Match decision

Chosen GERS `0e9d26db-cbeb-4969-af36-a0a71b11af6f` v4, score 33.4, dist 6.6 m,
area 410.6 m², sources Microsoft ML Buildings. nearest 6.6m score33.4 area411m2 incl greenhouse addition; house modelled forward, lower rear addition behind, identity_held.
Anchor = footprint ring vertex-mean (-94.16634185, 43.76591342), never the NRHP point [-94.16620358699998, 43.76579164200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2×31.8 m frame (u at 178°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 6.2 m / total 9.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004265 (mn20j, independent judge, not sculptor)

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 411m2 footprint incl. greenhouse stretches house to 17.2x31.8m; wraparound porch reduced to a front strip
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Hip/gable massing, front porch columns and clapboard palette attempted, but Corinthian columns/swags/spindlework, Palladian principal-gable window, eyebrow window and wraparound return are absent/token; walls blank. Identity_held.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
