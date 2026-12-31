---
nrhp_ref: '95001363'
name: Arizona Pioneers' Home
state: arizona
county: yavapai
city: Prescott
address: 300 S. McCormick St.
gers_id: b5c23e0b-2e7a-4d0a-9803-5269cfeb817c
overture_version: 2
status: finished
held_reason: null
lon: -112.4743358125
lat: 34.537355937499996
eave_height_m: 10.5
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001363
sculpt: sculpt.py
anchor:
  lon: -112.4743358125
  lat: 34.537355937499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000c503caa65c1e5cc0817a336abe44414004543882541e5cc0499d8026c24441408def8b4b551e5cc0acc612d6c6444140bc5983f7551e5cc0596c938ac64441401b2e724f571e5cc01ff30181ce444140f04c6892581e5cc049ba66f2cd4441407311df89591e5cc0b75d68aed34441405ebc1fb75f1e5cc0b9c5fcdcd04441408e5a61fa5e1e5cc07a724d81cc4441409a22c0e95d1e5cc0afb321ffcc444140b37e33315d1e5cc0e1d39cbcc8444140a69c2ff65e1e5cc0583849f3c7444140bef8a23d5e1e5cc05ad427b9c34441400b62a06b5f1e5cc0849b8c2ac3444140d520cced5e1e5cc044149337c0444140410b09185d1e5cc09d2b4a09c1444140c503caa65c1e5cc0817a336abe444140
  bbox:
  - -112.474592
  - 34.537061
  - -112.473908
  - 34.53771
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001363 — Arizona Pioneers' Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Arizona Pioneers' Home: 3-story Classical Revival red brick common bond, granite ashlar foundation, cross-shaped original with central block, large covered east front porch, square side wings, hipped composition-shingle roofs, central hipped dormer with paired windows, one brick chimney at main/north hip intersection, 1/1 windows evenly spaced, Classical columns in threes, 1916/1926/1929 wings same treatment. Photo p.1 viewed.

## Match decision

Chosen GERS `b5c23e0b-2e7a-4d0a-9803-5269cfeb817c` v2, score 90.0, dist 0.0 m,
area 2783.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 2784m2 merged complex of main+annex wings; modelled as three hipped wings following L outline, openings on outer modelled walls only.
Margin vs next listed candidate score: 68.0. Anchor = footprint ring
vertex-mean (-112.4743358125, 34.537355937499996), never the NRHP point [-112.47444418399999, 34.53756410500006].
Identity flag: awaiting judge; complex/merged footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 15°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 10.5 m / total 13.6 m from nomination
stories/dimensions and photo proportion. Palette wall [0.5, 0.24, 0.18, 1], roof
[0.34, 0.3, 0.28, 1], accent [0.93, 0.91, 0.86, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 95001363

Scores: 3.5/4/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: merged 2784 m2 complex footprint is modelled as three equal-height hipped wings, losing the cross-shaped central-block/east-porch hierarchy
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Three-storey red-brick massing, hipped roofs, evenly spaced 1/1-type windows on three floors, two-level columned porch, central dormer and brick chimney match the broad evidence. Columns are not grouped in threes and wing chronology/hierarchy is flattened.

Regression/detail check: Window grid is regular with no overlap; dormer/chimney correctly distinguished, no invented signage. Complexity follows the complex footprint rather than decoration.
