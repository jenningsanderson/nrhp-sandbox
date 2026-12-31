---
nrhp_ref: '83000428'
name: Cimarron Hotel
state: kansas
county: gray
city: Cimarron
address: 203 N. Main St.
gers_id: a236c8c0-a501-4c7e-9536-2d5e60749f6a
overture_version: 2
status: finished
held_reason: null
lon: -100.3484588
lat: 37.80818525
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000428
sculpt: sculpt.py
anchor:
  lon: -100.3484588
  lat: 37.80818525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000253a70734f1659c02b85402e71e74240c26c020c4b1659c08bd5308d70e742404bc6d6d84a1659c0e256410c74e74240ae9344404f1659c0830651ad74e74240253a70734f1659c02b85402e71e74240
  bbox:
  - -100.3485993
  - 37.8081223
  - -100.3483183
  - 37.8082482
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 83000428 — Cimarron Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge scores 3/4/2/4/4 = 3.4 HELD; largest discrepancy mansard as shallow hip, missing porch balustrade. Stage-5 fix applied; awaiting independent re-judge (Final scores in JUDGE.md).

## Evidence (Section 7 read; photos viewed)

1886-87 Second Empire three-story brick hotel, 5 bays front x 8 bays deep, 43 ft 2 in x 79 ft 2 in; segmentally arched second-floor windows (all but rear) with brick archivolts/drip moldings; three entrances on east (front) facade (lobby, stair hall, shop); full-width wooden front porch on square columns with simple wood balustrade at second-floor level; mansard roof with gabled dormers (3 east + 3 west faces, 8 north + 8 south), bracketed cornice/deep entablature, silver-painted metal roof. Photos/drawing viewed: east front with porch/balcony, south+east facades. Mapillary not used — NPS text/photos were sufficient. Where the Photos PDF returned a placeholder PNG, photos embedded in the Text PDF were rendered and viewed.

## Match decision

Chosen GERS `a236c8c0-a501-4c7e-9536-2d5e60749f6a` v2, score 36.6, dist 3.4 m, area 282.5 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen score 36.6, dist 3.4 m, area 282.5 m2, margin 15.3 over 245.4 m2 footprint 18.7 m N (rejected: north neighbour, would put hotel across street line). 24.0x13.9 m footprint matches 79x43 ft nomination dims. Identity confident.
Anchor = footprint ring vertex-mean (-100.3484588, 37.80818525), never the NRHP point (-100.34837694299995, 37.80826390200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -5.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/awnings as documented; lettering not modelled.
5. Stage-5 fix (judge 3/4/2/4/4): mansard rebuilt as steep frustum (lower face 7.0->9.6 m over 1.6 m run, ~58deg, with upper cap hip to 10.5 m) replacing shallow hip; all 22 gabled dormers reseated in the steep face (fronts moved out, bases lowered). Second-floor porch balustrade made legible: 33 balusters + mid rail + side returns to facade + corner newel posts (stage-3 rail rendered weakly). Regression check: bay rhythm/dormer count unchanged (8+8/3+3), no cupola added (drawing only, not in text).

Brick block, steep mansard (hip) silver roof with 8+8 side and 3+3 end gabled dormers, bracketed cornice, east porch+balcony rail, 5-bay front/8-bay sides, arched windows, 3 entrances. Eave 7.0 m (2 brick floors), total 10.5 m mansard; Overture height 6.63 m approx eave. Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 83000428 Cimarron Hotel

Independent judge (not sculptor). Evidence: nomination Section 7 + photos from sculptor cache (cache-ks2-3 / cache-ks2-9), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette check. Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/4/2/4/4 = 3.4
Verdict: HELD
Largest discrepancy: mansard modelled as a shallow hip roof and the documented second-floor porch balustrade is missing, flattening the Second Empire silhouette
footprintProblem: none

Critique: 5x8-bay brick block matches 43x79 ft dims and footprint; segmentally arched windows are regular, three east entrances, full-width porch columns, cornice band, silver roof and 8+8/3+3 gabled dormers present. But dormers sit on a shallow hip instead of a steep mansard face (photos/drawing), and porch roof/balcony floor has no balustrade rail. Chimneys present; no cupola in text (drawing only, not required). Fix: steepen mansard profile, seat dormers in it, add simple balustrade.

Regression/detail check: window regularity and bay rhythm checked against photos; silhouette details (chimneys, dormers, porch/tower/hoods, signage/lettering not modelled) checked — see critique. No complexity added without evidence noted beyond items flagged above.

## Re-judge stage-5 (independent, not sculptor/fixer)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: dormers are crude/sunk in the mansard face and chimneys rise to 11.2 m above the stated 10.5 m total height
footprintProblem: none
Stage-5 check vs stage-3 render/code: true steep mansard frustum (~58deg lower face) replaces shallow hip, dormers seated in it (8+8 sides, 3+3 ends), and second-floor porch balustrade with side returns/newels added and legible in render. Segmentally arched 5x8 bays regular, three entrances, cornice/brackets, silver roof retained; no regression. Pass bar met.
