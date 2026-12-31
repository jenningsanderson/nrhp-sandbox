---
nrhp_ref: '87001177'
name: Ottesen, Hans, House
state: utah
county: sanpete
city: Manti
address: 202 S. 200 W
gers_id: 5c133b62-bb41-49c3-8ce8-f8b330b56333
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.64106385
lat: 39.2623048
eave_height_m: 4.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001177
anchor:
  lon: -111.64106385
  lat: 39.2623048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000267ed64606e95bc0154a703491a14340b521b53f06e95bc0f6e2d58393a143405c7a8f8e06e95bc0b5215a8693a1434074bc5d8a06e95bc05bbcb3d194a14340c683d2bc08e95bc066f4a3e194a14340553ebac708e95bc0dfc0e44691a14340267ed64606e95bc0154a703491a14340
  bbox:
  - -111.6411609
  - 39.2622438
  - -111.6410064
  - 39.262356
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001177 — Ottesen, Hans, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1865-75 Hans Ottesen pair-house, 1.5-story oolite limestone Greek Revival, 3 rooms axial under gable, coursed rubble originally plastered facade, limestone sills/pedimented lintels, 1920s bungalow front porch, whole house plastered 1952, south chimney removed. Photo p.1 white plastered, porch viewed.

## Match decision

Score 90 point-in 153 m2 margin 81.5; accepted.
Anchor = footprint ring vertex-mean (-111.64106385, 39.2623048),
never the NRHP point [-111.64115599099995, 39.26233529800004]. Footprint 153.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.0 m, total 6.4 m scaled from Section 7/photos
vs footprint; Overture height 3.3114216327667236 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Roof lowered to photo pitch (ridge 6.4->5.9), gabled bungalow porch enlarged, pedimented-lintel band, axial 3-room openings regularized with side pairs, removed south chimney already omitted (north chimney shrunk); planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

## Judge reviews

# JUDGE — 87001177 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/3/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Openings sparse/bowtie and bungalow porch roof form/position weak; roof pitch high vs white plastered pair-house photo
footprintProblem: none
Fix instructions: Regularize axial 3-room openings, gabled bungalow porch, pedimented lintels, lower roof, omit removed south chimney

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Bungalow porch roof/position simplified; openings sparse on side elevations
footprintProblem: none
Regression check: Pitch lowered, porch added, openings regular vs stage 3; no regression
Justification: White plastered limestone pair-house with gable roof and front porch matches photo/palette. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
