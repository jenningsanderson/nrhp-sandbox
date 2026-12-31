---
nrhp_ref: '83002373'
name: Johnson, Louis, Barn
state: idaho
county: lincoln
city: Richfield
address: SW of Richfield
gers_id: 36e71eac-3a44-479a-90df-dca2b5e60aaf
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.229911075
lat: 43.0266033875
eave_height_m: 4.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002373
sculpt: sculpt.py
anchor:
  lon: -114.229911075
  lat: 43.0266033875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000007ea9447b78e5cc007301b5366834540c00c2142b78e5cc0dffe5c346483454062dc0da2b58e5cc0443a973d648345401411b4b8b58e5cc0156987646d834540cc2a6c06b88e5cc0f2eec8586d8345408a52e7f6b78e5cc048d7f10467834540c62bb583b68e5cc084937e0c678345409dac0782b68e5cc0efed4c576683454007ea9447b78e5cc007301b5366834540
  bbox:
  - -114.229982
  - 43.0264955
  - -114.229836
  - 43.0267759
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002373 — Johnson, Louis, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Barn approx 39x100 ft, shingled gambrel roof flared enclosed eaves, stone walls ~10 ft with frame extension ~6 ft above, nine symmetrically-spaced square four-pane windows on side walls at top of stone wall, shiplap gables, two square windows at gable peak flanking sliding hay door below pointed hay hood, loft door right of gable with outside staircase. Photo from northeast viewed.

## Match decision

Score 90/dist 0, footprint 30.9x11.4 m vs documented 30.5x11.9 m - strong; outline irregular (312 vs 363 m2) hence wrong-shape. Next candidate is a separate building. Chosen GERS `36e71eac-3a44-479a-90df-dca2b5e60aaf` v4, score 90.0, dist 0.0 m, area 312.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.229911075, 43.026603388), never the NRHP point (-114.22992549499997, 43.02659305700007).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at -89.2 degrees, 30.9x11.4 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Stone 3.0 m + frame to eave 4.9 m, gambrel total 8.6 m from photo.
Wall [0.24, 0.21, 0.19, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Gable front taken at south end (u+); cow opening in side wall not modelled. Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.90, footprintProblem: wrong-shape)

True gambrel steep-lower/shallow-upper, flared eaves; frame extension + shiplap gables dark brown-grey, stone dark lava; undocumented rear gable pair removed; open-riser stair; nine square four-pane windows enlarged. Cap: wrong-shape.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002373 Johnson, Louis, Barn (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: 39x100 ft length, nine square side windows at top of stone wall, gable hay door/hood, loft door and outside stair are present; footprint envelope matches documented size but outline irregular (wrong-shape, capped). Roof reads mostly gable with shallow upper slope, not a clear gambrel with flared enclosed eaves; stone/frame junction and cream upper band dominate; rear gable door/window pairing looks invented; stair is a solid ramp.

Fix instructions: 1. Rebuild true gambrel section (steep lower, shallow upper) with flared eaves. 2. Darken frame extension/shiplap gables to weathered brown-grey, keep stone dark lava. 3. Verify rear gable openings from text/photo or remove invented pair. 4. Open-riser stair to loft door; enlarge square four-pane side windows slightly.

Scores: 3/3.5/3/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Gambrel profile is weak/flattened and frame extension/gables are bright cream vs dark shiplap in photo.
footprintProblem: wrong-shape

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Stone, frame extension, shiplap gables and gambrel roof merge into one dark mass; envelope exceeds 39x100 ft.
footprintProblem: wrong-shape
