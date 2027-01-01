---
nrhp_ref: '84000149'
name: Ephraim Carnegie Library
state: utah
county: sanpete
city: Ephraim
address: 30 S. Main St.
gers_id: ad94efc3-3489-47b5-9734-b497eb11a6b7
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.58748555
lat: 39.36822093
eave_height_m: 6.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000149
anchor:
  lon: -111.58748555
  lat: 39.36822093
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f2adb4319be55bc0be95366623af4340630ad6389be55bc084132c6920af4340be61478897e55bc0679e5c5320af43404d05268197e55bc035e03d5123af4340f2adb4319be55bc0be95366623af4340
  bbox:
  - -111.587599
  - 39.368174
  - -111.5873721
  - 39.3682678
publishable: false
footprint_problem: unsure-match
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000149 — Ephraim Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1914-15 Ephraim Carnegie Library: 1-story brick, raised basement, flat roof, Beaux-Arts Classical, 5-bay facade pilasters + central projecting entrance pavilion, terra-cotta tile basement, modillion cornice + parapet, paired long windows per bay, raised brick edging, corbelled sills. Photo p.1 viewed.

## Match decision

Score 35.8, 4.2 m, 196 m2 but margin only 4.2 over adjacent trace; accepted on distance/size, identity held.
Anchor = footprint ring vertex-mean (-111.58748555, 39.36822093),
never the NRHP point [-111.58744359199994, 39.368136657000036]. Footprint 195.5 m2,
dist 4.2 m, score 35.8, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 7.2 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Identity still held (4.2 margin over adjacent trace; cache cannot prove it). Central entrance pavilion projected full scale (1.6 m, wider, taller parapet), pilasters on west facade, paired long windows, terra-cotta basement palette (roof-mat), modillion brackets; planar openings, basement windows unburied by shrinking plinth to building.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 84000149 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity held on 4.2 margin over adjacent trace; central projecting entrance pavilion, pilasters and modillion parapet flattened
footprintProblem: unsure-match
Fix instructions: Prove identity vs adjacent trace; project pavilion, paired long windows per bay, terra-cotta basement, modillion cornice

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held in tranche, stays HELD unless cache proves identity — it does not.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven (4.2 margin over adjacent trace); basement black/white lattice is real geometry, not terra-cotta tile; pilasters/modillion parapet flat
footprintProblem: unsure-match
Regression check: Entrance pavilion/steps added vs stage 3, but basement lattice is unevidenced complexity (regression)
Justification: Brick Carnegie library massing/pavilion improved, identity and basement execution hold it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
