---
nrhp_ref: '86002120'
name: Schroeder Lumber Company Bunkhouse
state: minnesota
county: cook
city: Schroeder
address: US 61
gers_id: 029d4998-c13f-4e63-8835-c446f4293360
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.89492927
lat: 47.54267658
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002120
sculpt: sculpt.py
anchor:
  lon: -90.89492927
  lat: 47.54267658
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e2dc706946b956c0515c9f8378c54740400d840948b956c04c2fd6dc76c547400ba139a146b956c0a1f1e95674c5474077d0910145b956c0115fdcfc75c54740e2dc706946b956c0515c9f8378c54740
  bbox:
  - -90.8950218
  - 47.5426129
  - -90.8948368
  - 47.5427403
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002120 — Schroeder Lumber Company Bunkhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Schroeder Lumber Company Bunkhouse, rectangular gable-roof saddle-notched log structure, wood shingles gable ends, SE facade central entrance flanked by single windows, third window in gable above entrance, open interior loft. Photo looking NW viewed: steep metal-looking roof, log walls.

## Match decision

Chosen GERS `029d4998-c13f-4e63-8835-c446f4293360` v2, score 19.0, dist 21.0 m,
area 100.1 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 21m score19 area100m2, assumptive identity_held.
Anchor = footprint ring vertex-mean (-90.89492927, 47.54267658), never the NRHP point [-90.89497893499998, 47.54292502200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×9.3 m frame (u at 127°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 3.4 m / total 6.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86002120 (mn20j, independent judge, not sculptor)

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: central SE entrance flanked by single windows with third gable window is not clearly oriented/legible
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Rectangular steep gable, log banding and regular windows are the right simple form and metal-looking roof palette fits photo; saddle-notched log ends, shingled gable ends and entrance composition are token. Assumptive nearest 21m/100m2.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
