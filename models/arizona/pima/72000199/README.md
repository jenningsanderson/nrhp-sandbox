---
nrhp_ref: '72000199'
name: Old Main, University of Arizona
state: arizona
county: pima
city: Tucson
address: University of Arizona campus
gers_id: 6c30db47-af88-40fc-8271-4378ed98c520
overture_version: 3
status: finished
held_reason: null
lon: -110.9534429
lat: 32.23188316
eave_height_m: 10.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000199
sculpt: sculpt.py
anchor:
  lon: -110.9534429
  lat: 32.23188316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000f25cdf8703bd5bc08cfc55dba81d4040dbf236db01bd5bc0627da8d9a81d4040b27389d901bd5bc054196b24ae1d404088f4dbd701bd5bc09ee6898cb31d40409f758d9603bd5bc0c865378eb31d404040564b9503bd5bc019f6c5efb71d404016a6ef3504bd5bc0aeb59cf0b71d404016a6ef3504bd5bc0ddc36f54b81d40404b88033205bd5bc072834655b81d40405c35745806bd5bc007431d56b81d40405c35745806bd5bc09040cddab71d404038a1100107bd5bc02500a4dbb71d404097c0520207bd5bc0c2323674b31d4040cc9fcac408bd5bc0ecb1e375b31d4040f61e78c608bd5bc03cd79c28ae1d40401f9e25c808bd5bc0f1097ec0a81d40409dae38e606bd5bc0c78ad0bea81d4040fccd7ae706bd5bc08e3c1059a41d40401558005306bd5bc08e3c1059a41d4040dfb76b5306bd5bc041e77f03a41d40409f5be84a04bd5bc01768d201a41d40409f5be84a04bd5bc011bf0754a41d4040527c218903bd5bc07cff3053a41d4040f25cdf8703bd5bc08cfc55dba81d4040
  bbox:
  - -110.953661
  - 32.2315676
  - -110.9532375
  - 32.232188
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 72000199 — Old Main, University of Arizona

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story elongated cross plan ~195x120ft, center section with wings N/S, four pyramidal-roofed towers ~50ft centered on four sides marking arched entries (primary E/W), raised basement, 12ft-wide roofed porch surrounding second story (shed roof, brick posts below, wood posts+rail above), Mansard-variant main roof, first story ashlar stone, second red brick. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `6c30db47-af88-40fc-8271-4378ed98c520` v3, score 90.0, dist 0.0 m, area 2051.2 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Old Main'.
Identity: point-in-footprint, name 'Old Main'.
Anchor = footprint ring vertex-mean (-110.9534429, 32.23188316), never the NRHP point [-110.95342690799998, 32.232011605000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted 63.1×36.7 m modelled block (shrink 0.92/0.92 of footprint bbox where merged/oversize), u at -90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.55, 0.3, 0.22, 1] roof [0.35, 0.36, 0.38, 1] accent [0.08, 0.12, 0.16, 1] (brick); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Continuous surrounding second-story porch built on all sides of both cross ranges (attached deck + roof slabs, brick posts below, wood posts and rail above); ashlar stone first story differentiated in trim under red-brick second story, raised-basement band; Mansard-variant steep hips with flat caps; windows only on modelled walls clear of recesses; panelized walls, flat arch panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 10.5 m / total 15.2 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 72000199 Old Main, University of Arizona (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/2.5/3/2.5/4 = 3.0
Verdict: HELD
Largest discrepancy: surrounding second-story porch reduced to two detached-looking slabs; stone first story not differentiated from red-brick second
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: two-story elongated cross plan ~195x120 ft, four pyramidal towers ~50 ft centered on four sides at arched entries, raised basement, 12-ft roofed porch surrounding second story (brick posts below, wood posts/rail above), Mansard-variant roof, ashlar stone first story, red brick second.
- Render front+opposite: cross plan, four pyramidal-capped towers and arched entries legible; roof reads as intersecting hips, not Mansard. Porch slabs only on two sides, columns stand away from recessed cross-plan walls and several bbox-edge arched windows float over porch/recesses; no porch rail. Bowtie shards in arched glazing; no unevidenced chimney/dormer/signage.
- Materials/palette: red-brick wall + grey roof + dark glass from sculpt.py, but single wall material loses stone/brick storey break (only a trim band). Footprint: point-in named Old Main, shrink 0.92, fit 4.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3/3.5/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: arched openings partly obscured/generic behind the continuous porch and towers read buried in porch/roof mass
footprintProblem: none

Score order: massing/openings/features/materials/footprint.

Critique: Continuous surrounding second-story porch now on all sides of both cross ranges (attached deck+roof slabs, brick posts below, wood posts/rail above) in front and opposite renders; ashlar stone first story in trim under red-brick second story with raised-basement band (sculpt.py palette; renderer ignores brick texture); Mansard-variant steep hips with flat caps, four pyramidal towers. Windows are flat arch strip panels on modelled walls clear of recesses; accent dark glass only. Point-in named footprint, shrink 0.92.

Regression / detail check: vs stage-3: detached porch slabs and single-material storeys fixed, no evidenced feature deleted; porch posts extending below deck line in render are geometry to grade, not floating openings; no unevidenced chimney/dormer/signage.
