---
nrhp_ref: '03001367'
name: Schubert Theatre
state: idaho
county: gooding
city: Gooding
address: 402 Main St.
gers_id: d4f7c0fc-5bd5-45c4-9f80-af688d1cc152
overture_version: 4
status: finished
held_reason: null
lon: -114.71252369999999
lat: 42.9415269
eave_height_m: 7.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001367
sculpt: sculpt.py
anchor:
  lon: -114.71252369999999
  lat: 42.9415269
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000746cf3b59dad5cc00909073186784540c14e56b19dad5cc0d08c34a78178454089230f4496ad5cc0dbc424b7817845403c41ac4896ad5cc01541f74086784540746cf3b59dad5cc00909073186784540
  bbox:
  - -114.7127509
  - 42.9414567
  - -114.7122965
  - 42.9415971
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 03001367 — Schubert Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1920 two-story red-brick two-part commercial theatre facing west, three bays (wide centre, double pilasters), recessed ticket-booth entry with red ceramic tile, paired 1/1 sash above (pair per flanking bay, two pairs centre), heavy classical wood cornice over brick corbeling, flat roof, 2.5-story fly at rear, chimney in SW corner of fly, plain north elevation with three doors. Photos 1-3 viewed (front, SE, SSE); marquee removed.

## Match decision

Chosen b468edac v4 score32.0 dist8.0m area147.6m2, nearest, assumptive flagged (score<34, <=25m on Main St). Rejected d1e72663 (221m2, south, 500-block latitude, abutting one-story neighbour) and 3d80834b (133m2 north segment) as neighbouring/fragment footprints; chosen outline appears truncated/fragmented vs auditorium depth, flagged.
Anchor = footprint ring vertex-mean (-114.711302075, 42.94117925), never the NRHP point
(-114.71284509399999, 42.94146023600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.7x16.0 m block on footprint axes
   (u at 90°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 9.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.22, 1], roof [0.25, 0.23, 0.22, 1], accent [0.75, 0.3, 0.25, 1], texture brick.
Gaps: Footprint depth 16m likely fragment of full auditorium/fly plan; width/rooting assumptive. Interior not modelled. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix + re-root (2026-12-30)
Match-bug correction: re-rooted to corrected top candidate d4f7c0fc v4
(score 32.2, dist 7.8m, area 565.6m2, height 7.46m) — 36.9m E-W x 15.3m N-S
outline east of Main St verifies as theatre depth/frontage (old footprint was
~130m from NRHP point). Model rescaled W15.3/D36.9: front block, auditorium,
2.5-story rear fly, 8 upper sash (pair/flanking + two pairs centre), double
pilasters, north doors/pair on north side. Invented marquee slab removed
(marquee removed per nomination); lintels added; accent now dark glass.
Cap remains: score <34 assumptive, fly/auditorium split inferred within outline.

## Judge reviews

# Independent judge — 03001367

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Chosen 147.6m2 outline is a truncated fragment (9.7x16.0m) for a two-story theatre plus 2.5-story rear fly; assumptive nearest match (score 32, <34) does not establish full auditorium depth/placement.
footprintProblem: too-small

Upper six sash are regular and three-bay front/pilasters/cornice/red brick read correctly, but only single pilaster boxes (not double), an invented marquee slab (photos show marquee removed), and fly massing compressed into the fragment depth.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check vs stage-3/prior: double pilasters, lintels and marquee removal are documented, eight upper sash stay regular (pair/flanking + two pairs centre), flat-roof + taller rear fly silhouette correct; no invented complexity. North pair/three doors present, small sash above first north door missing.
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ticket booth protrudes as a wall-material box rather than a recessed red-tile entry with double doors either side; auditorium/fly split inferred within the outline.
footprintProblem: none — corrected outline 15.3x36.9m/565.6m2 at 7.8m, height 7.46m, verifies frontage/depth/eave though match score 32.2 remains assumptive
