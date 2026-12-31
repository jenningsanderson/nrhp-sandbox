---
nrhp_ref: '82000350'
name: West Point Grade School
state: idaho
county: gooding
city: Wendell
address: Off I-86
gers_id: e02dad71-5cb5-456d-86a8-e7f32bc3ec34
overture_version: 4
status: finished
held_reason: null
lon: -114.79233305
lat: 42.7252455
eave_height_m: 3.9
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000350
sculpt: sculpt.py
anchor:
  lon: -114.79233305
  lat: 42.7252455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c06be1c3b6b25cc0b2a03028d35c45402db5de6fb4b25cc08e26721cd35c45405c397b67b4b25cc086713788d65c4540f0ef7dbbb6b25cc0aaebf593d65c4540c06be1c3b6b25cc0b2a03028d35c4540
  bbox:
  - -114.7924051
  - 42.7251926
  - -114.792261
  - 42.7252984
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 82000350 — West Point Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1941 Art Deco grade school 40x37ft, concrete-block walls (Flemish bond) on cast-concrete basement, low-pitched roof hipped to short lateral ridge, centred outset porch with flat roof, frieze moulding on squared Tuscan posts/pilasters, multi-light steel casements, original six-light doors with deep transoms, wide concrete stoop, basement entrance left, coal bin and brick exterior chimney right. Photo viewed SSW.

## Match decision

Chosen 6e80327a v4 score25.6 dist14.4m area196.4m2, nearest <=25m assumptive flagged; footprint 19x11.4m wider than documented 12.2x11.3m school, modelled at documented size centred in outline. Rejected 9d839bae (193m2 west neighbour) and 8e865395 (129m2 east).
Anchor = footprint ring vertex-mean (-114.7908057875, 42.7246931875), never the NRHP point
(-114.79225791199997, 42.72528153700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2x11.3 m block on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.9 m / total 5.7 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.74, 0.66, 1], roof [0.32, 0.3, 0.28, 1], accent [0.45, 0.42, 0.38, 1], texture concrete.
Gaps: Which of adjacent similar footprints is school is assumptive; window counts from photo/text rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix + re-root (2026-12-30)
Match-bug correction: re-rooted to corrected top candidate e02dad71 v4
(score 39.7, dist 0.3m, area 134.1m2); 11.6x11.5m outline verifies against
documented 40x37ft school. Model dims set to outline; documented asymmetric
side classroom doors added at different left/right positions, side windows
reduced accordingly, accent dark glass, concrete basement trim, dark brick
chimney. No identity cap remains from geometry; awaiting re-judge.

## Judge reviews

# Independent judge — 82000350

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Footprint is 19m wide vs documented 12.2m school and which adjacent similar footprint is the school is assumptive (score 25.6); identity/placement unproven despite good model.
footprintProblem: unsure-match

Documented 12.2x11.3m plan, low hip roof, centred flat-roof porch on posts, steps, exterior chimney and light concrete-block walls match text/photo well; side window counts are inferred. Held on footprint/identity alone.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check: asymmetric front library window and side classroom doors at different left/right positions are documented, windows stay regular multi-light rhythm, low hip roof/centred flat-roof porch silhouette matches SSW photo; no added complexity without evidence.
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Coal bin and pipe-railed basement entrance omitted; side window counts inferred and chimney coloured dark roof material rather than brick.
footprintProblem: none — 11.6x11.5m/134.1m2 outline at 0.3m, score 39.7, verifies documented 40x37ft plan
