---
nrhp_ref: '86002119'
name: Church of St. Francis Xavier--Catholic
state: minnesota
county: cook
city: Grand Marais
address: US 61
gers_id: c28820be-deb9-4cd2-91f7-d22d030942e4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.311878
lat: 47.75809632
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002119
sculpt: sculpt.py
anchor:
  lon: -90.311878
  lat: 47.75809632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004173e7d3f49356c0355eba490ce14740f3171f0bf69356c0f49c3e4c0ce147407cb60e0ef69356c07282db7f09e1474094991c88f69356c00742b28009e14740e797778bf69356c04ab3791c06e147401e1032daf49356c08c74f51906e147404173e7d3f49356c0355eba490ce14740
  bbox:
  - -90.3119229
  - 47.7579987
  - -90.3118181
  - 47.7581878
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002119 — Church of St. Francis Xavier--Catholic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

St Francis Xavier Catholic Church, small gable-roof clapboard 1-storey rectangular log nave 25x30ft, wood narthex centred south facade, vestry north, square belfry peaked roof south end of nave, wood shingles, 6/6 double-hung sash, concrete-block foundation. Photo ca1915 facing north viewed.

## Match decision

Chosen GERS `c28820be-deb9-4cd2-91f7-d22d030942e4` v1, score 33.3, dist 6.7 m,
area 142.0 m², sources OpenStreetMap. nearest 6.7m score33.3 area142m2 7.8x20.9 nave+narthex+vestry, identity_held assumptive.
Anchor = footprint ring vertex-mean (-90.31187800, 47.75809632), never the NRHP point [-90.31194108499994, 47.75793971300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.8×20.9 m frame (u at 180°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 3.9 m / total 7.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86002119 (mn20j, independent judge, not sculptor)

Scores: 4/2/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 6/6 sash rhythm and log-nave/clapboard distinction missing; openings sparse
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Small gable nave, centred narthex, north vestry and square belfry with peaked roof compose recognisably and palette is plausible; wood-shingle roof, concrete-block foundation and window rhythm are weak. Assumptive nearest 6.7m/142m2 incl. annexes vs 25x30ft nave.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
