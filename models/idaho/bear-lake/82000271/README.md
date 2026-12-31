---
nrhp_ref: '82000271'
name: Davis, E. F., House
state: idaho
county: bear-lake
city: Paris
address: 10 W. 2nd, North
gers_id: f7c40a91-1119-4f98-8f8e-7af6e3f8b408
overture_version: 2
status: finished
held_reason: null
lon: -111.4016005
lat: 42.2315207
eave_height_m: 3.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000271
sculpt: sculpt.py
anchor:
  lon: -111.4016005
  lat: 42.2315207
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007461a417b5d95bc0aef199ec9f1d4540635e471cb2d95bc0f0e0270ea01d45401c98dc28b2d95bc0bff4f6e7a21d4540aad6c22cb4d95bc04d81cccea21d45407a522635b4d95bc0419fc893a41d4540e5d4ce30b5d95bc07023658ba41d45407461a417b5d95bc0aef199ec9f1d4540
  bbox:
  - -111.401684
  - 42.231443
  - -111.401496
  - 42.231585
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 82000271 — Davis, E. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

One-story shiplap frame house NW corner W 2nd North/Main, built in increments: rectangular core gable-end facing street, gabled ells both sides (west deeper main entrance, east shallower secondary door), third ancillary section left rear, hip-roofed porches front intersections either side central section, rear ell screened porch tertiary door, three corbelled brick chimneys (main center, west ell outside wall, rear ell west wall), slender Tuscan porch columns, molded heads, corner framing, bed molding, metal gable knobs, large rectangular window centered main facade over covered panels, other 2/2 sash. Photo from south.

## Match decision

Chosen score 36.7 dist 3.3m area 173.9m2 L-shaped 15.5x15.7m envelope = core+ells+rear section. Chosen GERS `f7c40a91-1119-4f98-8f8e-7af6e3f8b408` v2, score 36.7,
dist 3.3 m, area 173.9 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4016005, 42.2315207), never the NRHP point
(-111.40145818899998, 42.23152852000004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 15.5×15.7 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.4 m / total 6.1 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.84, 0.8, 0.72, 1],
roof [0.4, 0.36, 0.32, 1], trim (second tone) [0.94, 0.91, 0.85, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Front south to street; ell split inside envelope from text/photo. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000271

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Roof planes of the core and both ells collide into a muddled mass and one chimney is grossly oversized.
footprintProblem: none

Nomination/photo: one-story shiplap house built in increments, gable-end core with large centered front window, gabled ells both sides, hip porches at both intersections, three corbelled chimneys. Model: core window, ells, porches and chimneys are all attempted in the L envelope, but proportions/roof junctions are confused and porch detail is thin.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): core/ell/rear roof ridges differentiated (6.1/4.95/4.6/4.55 m) so junctions read; chimneys slimmed to 0.55 m and seated; hip porches enlarged with columns/rails; central window + covered panels. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Core/ell roof junctions still collide and a small detached panel floats in iso view.
footprintProblem: none

Re-judge: differentiated ridge heights, slimmed seated chimneys, enlarged hip porches and central window are visible, but roof-junction confusion persists.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): floating detached panel removed/seated: stray rear window moved onto the rear wall, covered panels now flush-framed pairs and both hip porches given decks seating columns/rails/steps; core/ell roof junctions clarified by stepping ell/rear ridges down, reducing ell overhangs, valley flashing, eave fascias/bed molding and corner framing. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Rear walls are largely blank/invented and core/ell roof junctions still collide in iso.
footprintProblem: none

Stage-6 verified: floating rear panel is gone/seated, covered panels are flush framed pairs under the large central window, both hip porches have decks seating columns/rails/steps, and ell/rear ridges are stepped with valley flashing, fascias/bed molding and corner framing. Candidate byte-identical to stage-6; textured front view matches the south photo: gable-end core, porches at both front intersections, doors in both ells and three chimneys.

Openings stay 3 because a small gable window is invented, rear fenestration is blank or undocumented, and Tuscan/molded-head detail is thin. Bbox 15.08x16.00 m fits the L-shaped envelope with slight south overshoot and height 6.45 m vs 6.1 m total, so footprintProblem none. No regression from stage 5; seated panel and decked porches lift it over the pass line.
