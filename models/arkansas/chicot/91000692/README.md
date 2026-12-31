---
nrhp_ref: '91000692'
name: Carlton House
state: arkansas
county: chicot
city: Lake Village
address: 434 S. Lakeshore Dr.
gers_id: af366b99-9cef-40f6-b196-fd5d8d3ae6b1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.28312015
lat: 33.32603137
eave_height_m: 6.3
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000692
sculpt: sculpt.py
anchor:
  lon: -91.28312015
  lat: 33.32603137
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000558f8f7120d256c024b2b4f8b9a94040bc35fae21cd256c0a7069acfb9a9404003fc64d61cd256c05e06add1bca940409c55fa6420d256c070719efbbca94040558f8f7120d256c024b2b4f8b9a94040
  bbox:
  - -91.2832302
  - 33.325983
  - -91.2830101
  - 33.3260798
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000692 — Carlton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
1906 two-story wood-frame vernacular Colonial Revival, weatherboard, composition-shingled gable-hip combination roof, irregular plan, brick foundation, no chimney (original interior chimney removed), east front full-facade hipped-roof porch wrapping southern elevation on nine simple Colonial Revival columns, central two-story three-sided bay projection capped by eyelid window in gable end, diamond multiple-pane-over-one windows north of door, 1/1 sash elsewhere, single-leaf entry off porch, rear shed section with randomly placed sash and central rear door.

## Match decision

Chosen score 90.0 point-in-footprint, area 205.2m2 (20.2x10.2m incl. porch), margin 58.4; modelled 10.2m front width x 16m depth + wraparound porch within footprint.
Chosen GERS `af366b99-9cef-40f6-b196-fd5d8d3ae6b1` v4, candidate score 90.0,
dist 0.0 m from its source record point, area 205.2 m²,
sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.28312015, 33.32603137), never the NRHP point [-91.28306895699995, 33.326008985000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 10.2×16 m
   on footprint axes (u at -90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 6.3 m / total 8.9 m from nomination form and
story count. Wall [0.84, 0.81, 0.74, 1], roof [0.32, 0.3, 0.29, 1], accent [0.28, 0.34, 0.32, 1],
texture clapboard. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 91000692 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/91000692-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: wraparound porch roofs render as disjoint floating slabs and the documented front door in the central three-sided bay is displaced to the side wall
footprintProblem: none

## Critique

Two-story weatherboard massing, central three-sided bay with gable, eyelid-window simplification, wraparound porch deck with eight columns (nine documented) and no chimney are correct in intent. But the roof is a plain hip rather than the documented gable-hip combination, the irregular plan/rear shed section is simplified to a rectangle, four diamond-pane windows north of the door are reduced to two plain sash, and porch hip/shed roof pieces do not join cleanly in the render.

## Regression / detail check

Window regularity: mostly regular, but front composition (bay door, diamond panes) is weakened. Silhouette: bay gable present, no invented chimney/dormer; porch roof discontinuity is the regression-class defect.
