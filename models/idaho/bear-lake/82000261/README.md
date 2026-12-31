---
nrhp_ref: '82000261'
name: Ashley, Dr. George, House
state: idaho
county: bear-lake
city: Paris
address: 40 W. 2nd, North
gers_id: 92888a0b-afd3-4ee2-ac94-c14bf60743d4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4022977
lat: 42.231491
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000261
sculpt: sculpt.py
anchor:
  lon: -111.4022977
  lat: 42.231491
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004548ddcebed95bc055dae21a9f1d45404548ddcebed95bc024eeb1f4a11d45408d28ed0dbed95bc024eeb1f4a11d45408d28ed0dbed95bc0170caeb9a31d45408bc058dfc0d95bc07157af22a31d45408bc058dfc0d95bc055dae21a9f1d45404548ddcebed95bc055dae21a9f1d4540
  bbox:
  - -111.402397
  - 42.231418
  - -111.402225
  - 42.231559
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000261 — Ashley, Dr. George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Early-1890s short 1.5-story lap-sided ell-shaped frame Queen Anne cottage: lateral main block gable-end east, hipped west roof merging with tent-roofed clip-cornered ell at left front, hip-roofed porch crossing facade right of ell, entrance right of ell approx. centered, small gabled rear-left addition, two corbelled brick chimneys, hipped wall dormer on ell and gabled wall dormer on main block, molded/peaked window heads, larger windows bordered with smaller lights, porch spindlework, pierced brackets, ring-and-ball posts. Photo from southwest.

## Match decision

Chosen top candidate score 29.0 dist 11.0m area 170.4m2 L-shaped 14.2x15.6m (ell form converges); rejected plain 255m2 rectangle west (too big, no ell). Identity not proven by point-in-footprint: unsure-match, house inset in L envelope. Chosen GERS `92888a0b-afd3-4ee2-ac94-c14bf60743d4` v2, score 29.0,
dist 11.0 m, area 170.4 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4022977, 42.2314910), never the NRHP point
(-111.40248712699997, 42.231344783000054).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 14.2×15.6 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.6 m / total 6.4 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.78, 0.72, 0.62, 1],
roof [0.34, 0.3, 0.28, 1], trim (second tone) [0.94, 0.9, 0.82, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Front south per photo; ell/porch split inferred; match flagged unsure. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000261

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The clip-cornered tent-roofed ell and its hipped wall dormer are weak, and the L outline 11 m away is not proven to be this house.
footprintProblem: unsure-match

Nomination/photo: short 1.5-story ell cottage, tent-roofed clip-corner ell, hip porch with spindlework/ring-and-ball posts, wall dormers, two chimneys, peaked window heads. Model: porch, dormers, chimneys and ell are present but the main block is long/low and generic; identity rests on form convergence without point-in-footprint proof.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): clip-cornered ell built as clipped prism with steep tent roof and large hipped wall dormer; main block shortened/raised; porch spindle frieze and ring-and-ball posts. Identity cap remains identity-based. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: L outline 11 m away is unproven as this house; arched openings exaggerate the peaked window heads.
footprintProblem: unsure-match

Re-judge: clip-cornered ell with steep tent roof, large hipped wall dormer, porch spindlework and ring-and-ball posts are visible, but identity is unproven; unsure-match cap applies.
