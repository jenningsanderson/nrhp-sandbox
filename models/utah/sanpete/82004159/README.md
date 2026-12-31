---
nrhp_ref: '82004159'
name: Seely, John H., House
state: utah
county: sanpete
city: Mount Pleasant
address: 91 S. 5th West
gers_id: b7b3a701-52c3-48f8-9288-5301913639d6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.46447942
lat: 39.54554102
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004159
anchor:
  lon: -111.46447942
  lat: 39.54554102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000537ad6fbbdd5bc08ca438a2d6c54340594c1185bbdd5bc0be96a13bd2c54340c5083c8bb9dd5bc077a22424d2c5434060cd0182b9dd5bc04ca7751bd4c543400740811cb9dd5bc0cf296d16d4c54340e3c5c210b9dd5bc05df28986d6c543400537ad6fbbdd5bc08ca438a2d6c54340
  bbox:
  - -111.4645703
  - 39.5454755
  - -111.4644205
  - 39.5456126
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004159 — Seely, John H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1890 Victorian remodel of 1870 brick hall-parlor: 2-tier classical portico over front entrance with enriched pediment, dentiled cornices, Tuscan columns, spindled balusters; west side 2-tier portico + 1-story porch; corbelled chimneys, multiple hip roof, bracketed eaves, hipped dormer, tower element. Photo p.1 2-story brick, tall chimney, porticoes viewed.

## Match decision

Score 90 point-in 171 m2 margin 69.5; accepted.
Anchor = footprint ring vertex-mean (-111.46447942, 39.54554102),
never the NRHP point [-111.46451916699999, 39.54548348800006]. Footprint 170.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.4 m scaled from Section 7/photos
vs footprint; Overture height 3.2909998893737793 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Two-tier classical porticoes built out: pediment roof over upper tier, dentil brackets, baluster rails both tiers, hipped dormer enlarged + second dormer, corbelled chimney caps, brick palette deepened from orange-tan; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 82004159 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Two-tier classical porticoes read as plain slabs; dentils/Tuscan columns/balusters and tower/dormer detail missing; wall too orange-tan for brick
footprintProblem: none
Fix instructions: Build columned 2-tier porticoes with pediment/dentils, hipped dormer, corbelled chimneys; deepen brick palette

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Two-tier portico lower tier reads as solid cream block, not open Tuscan columns/balusters; tower/dormer detail weak
footprintProblem: none
Regression check: Brick palette corrected and porticoes added vs stage 3; solid porch infill is a geometry regression in readability
Justification: Victorian brick massing/hip/chimneys fit photo, portico execution below bar. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
