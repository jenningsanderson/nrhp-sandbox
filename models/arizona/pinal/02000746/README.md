---
nrhp_ref: '02000746'
name: Kochsmeier, Henry and Anna, House
state: arizona
county: pinal
city: Casa Grande
address: 403 W. Second Ave.
gers_id: 71ba0aa6-504b-468e-b29e-c56e908e614d
overture_version: 4
status: finished
held_reason: null
lon: -111.75956078
lat: 32.87576463
eave_height_m: 3.5
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000746
sculpt: sculpt.py
anchor:
  lon: -111.75956078
  lat: 32.87576463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000f1d4cd49cf05bc06982f2881b704040f15c29159ef05bc0d6ce8b6e187040405d8c81759cf05bc0c53bc09316704040b1ec38349bf05bc0c32f50ad197040400f1d4cd49cf05bc06982f2881b704040
  bbox:
  - -111.7596486
  - 32.875689
  - -111.7594729
  - 32.8758403
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000746 — Kochsmeier, Henry and Anna, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Kochsmeier House: Spanish Colonial Revival wood-frame white stucco, flat parapet roof, red clay tile porch covers, L-plan projecting wing with entry porch at junction, front porch partially enclosed by 3ft wall supporting wood posts with corbelled brackets, double wood entry doors, 4/4 windows with security bars, simple tapered stucco chimney on side. Photo: white stucco, tile porch, barred windows, arched side entry.

## Match decision

Chosen GERS `71ba0aa6-504b-468e-b29e-c56e908e614d` v4, score 35.2, dist 4.8 m,
area 141.8 m², sources OpenStreetMap, USGS Lidar.
score 35.2, dist 4.8m, area 141.8m2 vs <2000sqft; margin 24.9. Skewed-town axes 55.7deg; front -v (southeast).
Next candidate: 09e19c40-9cb2-40a2-bf81-293fe953a162 score 10.3 dist 29.7 m area 61.0 m².
Identity: identity confident-ish (score>=34 with margin).
Anchor = footprint ring vertex-mean (-111.75956078, 32.87576463), never the NRHP point [-111.75964028699997, 32.875832356000046].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 55.7°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.94, 0.91, 0.85] texture stucco, ROOF [0.62, 0.28, 0.18], ACCENT [0.16, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.5 m / total 4.9 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000746 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3.5/3.5/3.5/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: L-plan projecting wing is flattened into a single rectangle; stepped parapet coping and canales are absent
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Spanish Colonial white-stucco house <2000 sq ft: flat parapet, red-tile porch at junction of wings, 3 ft porch wall with wood posts and corbelled brackets, double wood doors, 4/4 barred windows, tapered stucco side chimney, arched side entry. Model has tile porch, low wall, posts/brackets, double door, security bars, chimney and side arch, matching photo front well. Rear tile porch and wing stepping missing. Footprint 141.8 m2, score 35.2 with margin. Palette white stucco/red tile checked; renderer front view is usable here.

## Regression / detail check
Stage-3 bars/brackets/chimney documented, no regression; windows regular. No invented signage/dormer; canales omission noted.
