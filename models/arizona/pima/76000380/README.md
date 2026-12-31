---
nrhp_ref: '76000380'
name: Warner, Solomon, House and Mill
state: arizona
county: pima
city: Tucson
address: 350 S. Grand Ave.
gers_id: 63c52a3d-6a0c-4e66-ab19-136ba96c92a7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest <=25m'
lon: -110.98859108
lat: 32.21465473
eave_height_m: 4.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000380
sculpt: sculpt.py
anchor:
  lon: -110.98859108
  lat: 32.21465473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000005ad18b7f44bf5bc0ab03c534781b40406138d73043bf5bc0103fff3d781b404031b43a3943bf5bc0e40f069e7b1b4040362383dc45bf5bc044183f8d7b1b40404d6551d845bf5bc0f1bdbf417b1b404017f032c346bf5bc020425c397b1b40404774cfba46bf5bc09fcbd424781b40405ad18b7f44bf5bc0ab03c534781b4040
  bbox:
  - -110.988694
  - 32.214604
  - -110.988476
  - 32.21471
publishable: false
footprint_problem: complex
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
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest <=25m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000380 — Warner, Solomon, House and Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

L-shaped single-story adobe, one room deep, flat roof with parapet, stuccoed exterior, wood-framed doors/windows, 2ft walls, 10-13ft ceilings, basalt foundation, corner fireplaces (exterior chimney form undocumented — none), adobe patio wall. Mill ruins/demolished, not modelled. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `63c52a3d-6a0c-4e66-ab19-136ba96c92a7` v2, score 33.3, dist 6.7 m, area 226.8 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Identity: nearest 6.7m score33.3, L-size convergence; mill demolished 1929 — house only modelled.
Anchor = footprint ring vertex-mean (-110.98859108, 32.21465473), never the NRHP point [-110.98855086099996, 32.21454496600006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×19.5 m modelled block (shrink 0.95/0.95 of footprint bbox where merged/oversize), u at 90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.88, 0.82, 0.7, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Right/back windows moved off the bounding box onto the notch walls, leg east wall and leg back wall; basalt foundation reassigned from near-black accent to roof material in basalt tone on both ranges, flat slabs pale trim; patio wall attached to the leg; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.2 m / total 4.6 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 76000380 Warner, Solomon, House and Mill (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/2/2.5/2.5/2.5 = 2.5
Verdict: HELD
Largest discrepancy: right/back windows float across L-plan notch and basalt foundation renders as black accent band
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: L-shaped single-story adobe, one room deep, flat roof/parapet, stucco, wood doors/windows, 2-ft walls, basalt foundation, corner fireplaces, adobe patio wall; mill ruins/demolished, not modelled. Photo shows low flat-roofed adobe ranges in landscape.
- Render front+opposite: L ranges with pale flat roofs behind parapets and patio wall present, front door/windows on modelled wall; right-segment windows and one back window float in the L notch (bbox edges). Patio wall reads detached at bbox edge. Bowtie glazing; no unevidenced chimney/dormer/signage (fireplace chimneys undocumented, correctly absent).
- Materials: light stucco/pale roof correct, but foundation band uses accent near-black glass, a black band rather than basalt. Footprint: assumptive nearest 6.7 m, score 33.3, identity_held, house+mill complex with mill gone, fit capped 2.5.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3/3/2.5 = 3.1
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (identity_held, house+mill complex) caps footprint fit at 2.5; patio wall reads detached in opposite render
footprintProblem: complex

Score order: massing/openings/features/materials/footprint.

Critique: L ranges roofed with pale flat slabs behind parapets; right/back windows now on notch walls, leg east/back walls as flat strip panels, none floating in the L notch. Basalt foundation in roof material (basalt tone) on both ranges instead of near-black accent, though it still reads as segmented dark banding; accent dark glass only. Light stucco/pale roof palette correct; mill correctly absent.

Regression / detail check: vs stage-3: floating notch windows and black foundation band addressed; patio-wall gap in opposite view is at most a minor attachment read, not an opening regression; no unevidenced chimney/dormer/signage (fireplace chimneys correctly absent).
