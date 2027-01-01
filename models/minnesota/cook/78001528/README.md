---
nrhp_ref: '78001528'
name: Lightkeeper's House
state: minnesota
county: cook
city: Grand Marais
address: 12 S. Broadway
gers_id: c2dcdc4c-cb43-4f1f-a25e-06681fece9b1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.33266083
lat: 47.74901192
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001528
sculpt: sculpt.py
anchor:
  lon: -90.33266083
  lat: 47.74901192
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005f40d422479556c0b11303c9e0df474085d5b37b4d9556c0694d98d5e0df47400e74a37e4d9556c07c7c4276dedf47401d7f5825479556c02f83d668dedf47405f40d422479556c0b11303c9e0df4740
  bbox:
  - -90.3328549
  - 47.7489749
  - -90.3324668
  - 47.7490489
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001528 — Lightkeeper's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1896 Lightkeeper's House, 2-storey vernacular frame mechanics cottage, sawtooth shingles entire 2nd storey+entrance portico, narrow-lap clapboard 1st, rectangular plan slight projecting central bay, gable roof slate diamond pattern, concrete/brick-veneer foundation, museum. Photo SW perspective viewed: front gable, side gable dormer/bay, small portico.

## Match decision

Chosen GERS `c2dcdc4c-cb43-4f1f-a25e-06681fece9b1` v1, score 40.0, dist 0.0 m,
area 234.1 m², sources OpenStreetMap. score40 dist0 name Cook County History Museum (its museum use) area234m2 elongated 8.2x29 incl rear additions; house modelled forward, lower rear ell behind.
Anchor = footprint ring vertex-mean (-90.33266083, 47.74901192), never the NRHP point [-90.33268449899998, 47.74897567600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.2×29.0 m frame (u at 90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 78001528 (mn20j, independent judge, not sculptor)

Scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: 234m2 elongated 8.2x29m footprint/rear ell overwhelms the 2-storey cottage; windows float off the rear volume
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Gable house, portico, dormer/bay and chimney attempted, but sawtooth-shingle 2nd storey vs narrow-lap 1st, slate diamond roof, projecting central bay and foundation do not read; openings sparse/misplaced. Name match is museum use, footprint incl. rear additions.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
