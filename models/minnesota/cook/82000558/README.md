---
nrhp_ref: '82000558'
name: Naniboujou Club Lodge
state: minnesota
county: cook
city: Grand Marais
address: E of Grand Morals on US 61
gers_id: 15b05117-caed-4bbd-9d06-9f955640cb2a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.04949707
lat: 47.81682512
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000558
sculpt: sculpt.py
anchor:
  lon: -90.04949707
  lat: 47.81682512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000caeda87b2e8356c0c117cb9992e84740f2a501cd318356c04a9fb18a92e84740db7a3ce3318356c0c2233b808fe84740075449ae2c8356c0c2233b808fe84740dd442dcd2d8356c0d594641d8ee84740fcdc75db2a8356c0d70231bf89e84740d33252ef298356c08a37d7d589e84740cd446c0b2a8356c0a23726d588e8474032c85d84298356c0798a66af88e847402cda77a0298356c0e652019c83e847402d3f7095278356c052adcfe682e8474021f07673278356c0b1259af683e8474075a9b640278356c047e0b4858ce847401b75bee9278356c0718d74ab8ce84740f165a208298356c01151f1248ee84740441fe2d5288356c064ab70708ee84740eb048fca288356c06f8104c58fe8474085f4caab298356c06f8104c58fe84740d33252ef298356c04bab21718fe8474097e656082b8356c0aadb341191e84740a823360e2b8356c0a3eab2f391e8474097e656082b8356c020f2f16492e84740e4970ba62b8356c05cae7e6c92e84740848fd2b62b8356c0b435c75e94e847405f96766a2e8356c079793a5794e84740caeda87b2e8356c0c117cb9992e84740
  bbox:
  - -90.0499199
  - 47.8164948
  - -90.0492708
  - 47.8170279
publishable: false
footprint_problem: wrong-shape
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

# 82000558 — Naniboujou Club Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928-29 Naniboujou Lodge, 2-storey wood, east+west wings intersecting central main/dining section 30x80ft, 14 pairs French doors, polygonal towers at wing junctions, dormered gambrel roof, natural wood shingles all over, multipane windows, large sharply-pointed 2nd-floor windows above French doors (2-storey arcade), massive stone fireplace interior. Photos: architect conception aerial + lodge views viewed.

## Match decision

Chosen GERS `15b05117-caed-4bbd-9d06-9f955640cb2a` v1, score 21.6, dist 68.2 m,
area 1050.9 m², sources OpenStreetMap. name-sim 0.86 Naniboujou Lodge area1051m2 at 68.2m (NRHP point offset), identity by name; complex footprint simplified to central+wings+towers.
Anchor = footprint ring vertex-mean (-90.04949707, 47.81682512), never the NRHP point [-90.04840963399994, 47.81634094700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 70.4×31.8 m frame (u at 133°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 6.4 m / total 10.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82000558 (mn20j, independent judge, not sculptor)

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: dormered gambrel roof replaced by hip roofs and 14-pair French-door/pointed-window arcade reduced to six central bays
footprintProblem: wrong-shape

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Central section, wings and polygonal junction towers with cones and wood-shingle palette are attempted, but wing/central proportions, multipane windows, dormers and two-storey arcade do not compose; render fragments. Name-matched 1051m2 complex footprint simplified.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
