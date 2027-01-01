---
nrhp_ref: '80004261'
name: Leland, Muret N., House
state: minnesota
county: faribault
city: Wells
address: 410 2nd Ave., SW
gers_id: dd55ad27-15b5-4619-b457-fc4e82087176
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.72939585
lat: 43.743416
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004261
sculpt: sculpt.py
anchor:
  lon: -93.72939585
  lat: 43.743416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003ceea53aae6e57c09ffa511e27df454090f238b1ac6e57c05734e72a27df4540e90c8cbcac6e57c0736f34362adf4540a6e0df56b06e57c0affdae192adf4540e185634cb06e57c00492b06f27df45409b0de83bae6e57c010caa07f27df45403ceea53aae6e57c09ffa511e27df4540
  bbox:
  - -93.7295129
  - 43.7433813
  - -93.7292903
  - 43.7434757
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 3.0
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

# 80004261 — Leland, Muret N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1886 2.5-storey Queen Anne clapboard, limestone foundation, irregular plan multiple gables, conical turret from 2nd floor, front+side pedimented porches, porte-cochere pyramidal roof finial turned posts bracketed eaves spandrels, shingled turret/gables multipane windows, 2nd-storey spandrelled porch, decorated bargeboards. Photo west viewed.

## Match decision

Chosen GERS `dd55ad27-15b5-4619-b457-fc4e82087176` v4, score 23.7, dist 16.3 m,
area 169.7 m², sources Microsoft ML Buildings. REJECT nearest 92m2 9.4x9.9 too small for documented Queen Anne+porte-cochere; chosen 170m2 10.3x17.7 at 16.3m, identity_held.
Anchor = footprint ring vertex-mean (-93.72939585, 43.74341600), never the NRHP point [-93.72967467099994, 43.74356091200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×17.7 m frame (u at 91°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 6.6 m / total 10.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004261 (mn20j, independent judge, not sculptor)

Scores: 2/2/3/3/2 = 2.40
Verdict: HELD
Largest discrepancy: blank clapboard walls and misplaced/floating chimney; turret, porches and porte-cochere do not compose as in photo
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Multiple gables, conical turret and pyramidal porte-cochere are attempted and palette is right, but shingled turret/gables, multipane windows, spandrelled 2nd-storey porch, bargeboards and turned posts are absent/token. Rejected-nearest/chosen 170m2 identity_held.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
