---
nrhp_ref: '83002069'
name: Knowles Grain Elevator
state: oklahoma
county: beaver
city: Knowles
address: U.S. 64
gers_id: a05f6b8f-174a-4030-a55d-6be716db26ff
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 2.6, verdict HELD); ships with quality
  noted, iteration continues; awaiting judge; identity_held exact-name at 248 m from
  NRHP point
lon: -100.19451265
lat: 36.87565858
eave_height_m: 9.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002069
sculpt: sculpt.py
anchor:
  lon: -100.19451265
  lat: 36.87565858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ca840431750c59c08a3db48f15704240257a19c5720c59c0ea09a6f512704240c0b4a84f720c59c0aebdaa0e14704240a23fd939720c59c067c92df713704240e4310395710c59c0e945ed7e15704240f6cda21c710c59c06006befd14704240af7d01bd700c59c08494e9e1157042405a1aaec4720c59c0233ec10f1870424024777d8b730c59c0a76acc351670424071cc0de1730c59c09bbc129216704240893cee00740c59c04862934616704240412ecc9d740c59c024ce2fef16704240ca840431750c59c08a3db48f15704240
  bbox:
  - -100.1946528
  - 36.8755786
  - -100.194381
  - 36.8757343
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; below judge pass bar (mean 2.6, verdict HELD); ships with
    quality noted, iteration continues; awaiting judge; identity_held exact-name at
    248 m from NRHP point
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002069 — Knowles Grain Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1913 wooden-frame grain elevator, corrugated sheet metal, extended stepped gabled loft roof, north loft open loading-bay window, north door/metal loading spout/window at loft base, single windows E/W/S loft, south lean-to unloading shed, open double doors E+W, east single-story machinery lean-to, horizontal support planks bolted to walls; photo: tall headhouse, stepped roofs, round bin east, spout.

## Match decision

Chosen GERS `a05f6b8f-174a-4030-a55d-6be716db26ff` v1, score 25.0, dist 247.6 m,
area 191.8 m², sources OpenStreetMap, name Knowles Grain Elevator.
exact-name candidate 'Knowles Grain Elevator' score 25 (name-sim 1.00) but 247.6 m NW of NRHP point (point apparently town/road location); no nearer named candidate; identity_held name-reassigned.
Anchor = footprint ring vertex-mean (-100.19451265, 36.87565858), never the NRHP point
(-100.19198838199998, 36.874526907000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×9.0 m block (centre offset 0.0,0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: loft windows moved onto the narrower headhouse faces (no longer floating on main plane); east round bin shrunk/pulled in and lean-tos reduced toward footprint; north door and loading spout aligned under north loft loading bay.

Heights eave 9.0 m / total 15.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002069 Knowles Grain Elevator
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: loft window on the front plane floats in air in front of the narrower headhouse, and the round bin/lean-tos extend well outside the chosen footprint.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Stepped gabled headhouse over the main corrugated-metal block, horizontal support bands, lean-to sheds, loading spout, double doors and east round bin capture the elevator type and photo. Openings are sparse/misplaced (floating loft window), north loading-bay/spout relationship is unclear, proportions read squat, and identity is held: exact-name footprint is 247.6 m from the NRHP point.
Regression/detail check: Window regularity fails at the floating loft window; bin/headhouse silhouette present but spout and lean-to junctions need fixing, no signage.
