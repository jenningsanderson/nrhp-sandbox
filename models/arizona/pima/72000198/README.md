---
nrhp_ref: '72000198'
name: Cordova House
state: arizona
county: pima
city: Tucson
address: 173-177 N. Meyer Ave.
gers_id: cbeaaf14-fc3b-4506-9d04-e42726d3b74b
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned from museum merged footprint'
lon: -110.97469723
lat: 32.22391617
eave_height_m: 4.0
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000198
sculpt: sculpt.py
anchor:
  lon: -110.97469723
  lat: 32.22391617
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f24a485a60be5bc0cc0d863aac1c4040b0b4424761be5bc02bba9ae1ab1c404040ceead360be5bc04bb1a371a81c404044c769e363be5bc03904334ba71c4040a3a190ae63be5bc06a8e07b6a51c404016dfabb15fbe5bc01c8f6335a71c4040f24a485a60be5bc0cc0d863aac1c4040
  bbox:
  - -110.9748467
  - 32.2238071
  - -110.9745907
  - 32.224006
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned from museum merged footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000198 — Cordova House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Single-story L-plan unfired adobe, cement plaster, flat roof with slight later parapet of fired adobe brick, no porches/overhangs, doors open directly to Meyer Ave street, simple panel doors with narrow fixed lights on three sides, double-hung windows, simple wood trim. Short leg of L faces east/Meyer. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `cbeaaf14-fc3b-4506-9d04-e42726d3b74b` v2, score 26.1, dist 13.9 m, area 193.1 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'La Casa Cordova'.
Identity: REJECT point-in 'Tucson Museum of Art' 2122m2 merged; choose 'La Casa Cordova' 193m2 dist13.9m by name/size convergence.
Anchor = footprint ring vertex-mean (-110.97469723, 32.22391617), never the NRHP point [-110.97481642999998, 32.22368181100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×19.8 m modelled block (shrink 0.82/0.82 of footprint bbox where merged/oversize), u at -90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.88, 0.82, 0.7, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Front/right openings moved off the bounding box onto the L leg front, notch wall and leg east wall (none floating over the notch); fired-brick parapet reassigned from near-black accent to roof material in fired-brick tone, flat slabs pale trim; accent dark glass only; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.0 m / total 4.4 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 72000198 Cordova House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/2/2/2.5/2.5 = 2.4
Verdict: HELD
Largest discrepancy: front/right openings placed on bounding-box edges float across the L-plan notch; parapet course renders as black accent band
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: single-story L-plan unfired adobe, cement plaster, flat roof, slight fired-adobe-brick parapet, no porches/overhangs, doors direct to Meyer Ave, panel doors with narrow lights on three sides, double-hung windows, short L leg east/Meyer.
- Render front+opposite: L massing and pale flat roofs behind parapet are present and porch correctly absent, but F-segment door/window at t=.6/.82 and right-segment window float in air where no wall exists (bbox, not modelled wall). Remaining openings regular dark glass with bowtie shards.
- Materials: light stucco/pale roof correct, but fired-brick parapet band uses accent (near-black glass) material, reading as a black band, not brick. Footprint: identity_held reassigned to named La Casa Cordova (193 m2, 13.9 m), modelled shrink 0.82, fit 2.5.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: identity_held reassignment to La Casa Cordova footprint with 0.82 shrink caps footprint fit at 2.5
footprintProblem: too-small

Score order: massing/openings/features/materials/footprint.

Critique: L-plan massing with pale flat roofs behind parapet and correctly no porch; front/right openings now on L-leg front, notch wall and leg east wall as flat strip panels, none floating over the notch in front or opposite renders. Fired-brick parapet now in roof material (fired-brick tone), flat slabs pale trim, accent dark glass only, so the black accent band is gone. Features remain plain (documented plainness, but door lights/parapet detail minimal).

Regression / detail check: vs stage-3: bbox-edge floating openings and black parapet band both removed, no new unevidenced complexity; window regularity checked, shards are painter-sort only; no porch/chimney/dormer/signage added.
