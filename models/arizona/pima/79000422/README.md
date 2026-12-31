---
nrhp_ref: '79000422'
name: Old Library Building
state: arizona
county: pima
city: Tucson
address: University of Arizona campus
gers_id: 4ab4b25d-63f0-4f6b-90db-78f16bc75571
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held merged museum footprint shrunk/offset
lon: -110.95575196
lat: 32.23254205
eave_height_m: 12.5
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000422
sculpt: sculpt.py
anchor:
  lon: -110.95575196
  lat: 32.23254205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c00000000a8e2c62dbd5bc0f1321e00cc1d4040b642fdd332bd5bc04a3668f9cb1d4040c263e4d132bd5bc06b33a9fcc61d4040d4449f8f32bd5bc0fff27ffdc61d40401d2be74130bd5bc0be310400c71d4040886b104130bd5bc0fa69920ec51d40405871aab530bd5bc0fa69920ec51d4040dbf3a1b030bd5bc018320d79ba1d4040b366bf492ebd5bc06b30687cba1d4040b366bf492ebd5bc0d0f5d8f1ba1d40402bbd361b2bbd5bc0b8b30af6ba1d4040c2fbaa5c28bd5bc00cb265f9ba1d4040f79b3f5c28bd5bc0e8ad7081ba1d40409369d9ff25bd5bc0a7ecf483ba1d4040f3881b0126bd5bc0bd6a0a09bd1d404052a85d0226bd5bc0dfaa460ac01d4040e767340326bd5bc097dea3a3c11d404065a9f57e23bd5bc0551d28a6c11d40402f09617f23bd5bc0ae1a3a2cc31d4040ee47e58123bd5bc087d052c3c81d40402e008dd225bd5bc034d2f7bfc81d4040eb77bc2429bd5bc04c14c6bbc81d4040eb77bc2429bd5bc01615713ac91d4040621ee85729bd5bc01615713ac91d40402c7e535829bd5bc02d6bac0eca1d40406cbd95db2cbd5bc0b0eda309ca1d4040017d6cdc2cbd5bc086f2f400cc1d404000a8e2c62dbd5bc0f1321e00cc1d4040
  bbox:
  - -110.9562273
  - 32.2322532
  - -110.9552915
  - 32.2327882
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity_held merged museum footprint shrunk/offset
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000422 — Old Library Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Original 3-story E-shaped building 110x195ft, modified Renaissance, steel frame, English-bond red rug-faced brick, terra-cotta trim, large arched wood windows S/W/E, south entry three arched doorways with receding voussoirs, broad tiled walkway. Later additions not modelled. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `4ab4b25d-63f0-4f6b-90db-78f16bc75571` v2, score 90.0, dist 0.0 m, area 3767.5 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Arizona State Museum'.
Identity: point-in 'Arizona State Museum' — Old Library is now museum building; merged footprint (3767m2) shrunk to 110x195ft E-plan, offset to south historic block, identity_held.
Anchor = footprint ring vertex-mean (-110.95575196, 32.23254205), never the NRHP point [-110.95564504099997, 32.23240034000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 59.9×35.5 m modelled block (shrink 0.68/0.6 of footprint bbox where merged/oversize), u at 180°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.55, 0.3, 0.22, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (brick); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Low hipped roofs with wide eaves over the spine and all three E-plan legs replacing the flat spine slab and open-topped legs; terra-cotta bands carried onto the legs; leg inner/outer and rear-end arched windows added (rear no longer blank); panelized walls, flat arch panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 12.5 m / total 14.2 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 79000422 Old Library Building (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 2.5/3/2.5/3.5/2 = 2.7
Verdict: HELD
Largest discrepancy: E-plan legs roofless and flat roof contradicts hipped roof in photos; merged museum footprint shrunk/offset
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: original 3-story E-shaped building 110x195 ft, modified Renaissance, steel frame, English-bond red rug-faced brick, terra-cotta trim, large arched wood windows S/W/E, south entry three arched doorways with receding voussoirs, broad tiled walkway; photos show low hipped roof with wide eaves. Later additions not modelled.
- Render front+opposite: E plan, south triple-arch entry, steps and two tiers of arched windows legible; but flat pale roof only on front spine, three legs open-topped, no hipped roof/eaves, side-leg windows sparse and rear blank, terra-cotta bands only on spine. Bowtie arched glazing; openings on modelled walls; no unevidenced chimney/dormer/signage.
- Materials: red brick wall/pale roof/dark glass palette from sculpt.py correct for brick/terra-cotta read. Footprint: point-in Arizona State Museum merged 3768 m2, shrunk 0.68/0.6 and offset to south historic block, identity_held, fit 2.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3.5/3.5/2 = 3.2
Verdict: HELD
Largest discrepancy: merged museum footprint shrunk 0.68/0.6 and offset to south historic block, identity_held, caps footprint fit at 2
footprintProblem: merged

Score order: massing/openings/features/materials/footprint.

Critique: Low hipped roofs with wide eaves over spine and all three E-plan legs replace flat spine slab/open-topped legs, legible front+opposite; terra-cotta bands carried onto legs, leg inner/outer and rear-end arched windows added as flat arch strip panels so rear is no longer blank, south triple-arch entry retained. Red-brick wall palette in sculpt.py (renderer ignores texture), accent dark glass only.

Regression / detail check: vs stage-3: roofless legs, missing hip roof and blank rear fixed with photo/text-evidenced features; openings regular, shards painter-sort; no unevidenced chimney/dormer/signage.
