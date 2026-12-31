---
nrhp_ref: '82001622'
name: Coronado Hotel
state: arizona
county: pima
city: Tucson
address: 410 E. 9th St.
gers_id: 010da096-7c38-4f50-98c9-2d3e4a6e4f8d
overture_version: 2
status: finished
held_reason: null
lon: -110.96535669
lat: 32.22363634
eave_height_m: 10.8
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001622
sculpt: sculpt.py
anchor:
  lon: -110.96535669
  lat: 32.22363634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c82f7205cabd5bc090341367a01c4040ec9227ffc9bd5bc02ddd6e939b1c40401e6e8786c5bd5bc07bd6daa09b1c40409beb8f8bc5bd5bc0c4f9e5dda21c404076f2333fc8bd5bc0dc3bb4d9a21c404017d3f13dc8bd5bc0c59dc195a21c4040cff57d38c8bd5bc05b7d7555a01c4040f26904d1c9bd5bc066b56565a01c4040c82f7205cabd5bc090341367a01c4040
  bbox:
  - -110.9654554
  - 32.2234978
  - -110.965181
  - 32.2237203
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001622 — Coronado Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Three-story Spanish Colonial Revival, L-shaped brick/stucco opening to NW corner intersection, stuccoed walls, low-pitched hip roofs red Spanish tile, projecting wood cornice on paired brackets at outer corners, symmetrical fenestration, rectangular tripartite steel casements with wooden shutters/plain sills, Churrigueresque entry surround. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `010da096-7c38-4f50-98c9-2d3e4a6e4f8d` v2, score 62.5, dist 2.5 m, area 543.7 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Coronado Hotel'.
Identity: name-sim 1.00 'Coronado Hotel' dist2.5m.
Anchor = footprint ring vertex-mean (-110.96535669, 32.22363634), never the NRHP point [-110.96520100999999, 32.22374264200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.8×23.6 m modelled block (shrink 0.96/0.96 of footprint bbox where merged/oversize), u at 0°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.88, 0.82, 0.7, 1] roof [0.62, 0.28, 0.18, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Right/back windows moved off the bounding box onto the notch walls, leg east/back walls and front-range right wall (none in the L notch); corner entry with stacked Churrigueresque surround, arch light and balcony at the front-left corner replacing the generic centre surround; tripartite casements with shutter panels, photo chimneys, cornice brackets on two faces; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 10.8 m / total 13.0 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001622 Coronado Hotel (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/2/2.5/3.5/3.5 = 2.9
Verdict: HELD
Largest discrepancy: right/back windows float across L-plan notch; corner Churrigueresque entry replaced by generic center-front surround
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: three-story Spanish Colonial Revival L-shaped brick/stucco opening to NW corner, low hip roofs red Spanish tile, projecting wood cornice on paired brackets at outer corners, symmetrical fenestration, tripartite steel casements with wood shutters/plain sills, Churrigueresque entry; photos show corner entry, small balconies, chimneys, near-flat hip roof.
- Render front+opposite: L massing, red hip roofs and three window tiers legible; right/back segment windows float in L notch (bbox edges), entry duplicated arch at center front not corner, shutters/balconies/chimneys absent, brackets/cornice front only. Bowtie glazing shards; no unevidenced dormer/signage.
- Materials: light stucco/red tile/dark glass palette correct. Footprint: named Coronado Hotel dist 2.5 m, shrink 0.96, fit 3.5.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: corner entry surround and tripartite casements remain simplified against Churrigueresque/shutter detail in photos
footprintProblem: none

Score order: massing/openings/features/materials/footprint.

Critique: L massing with red hip roofs and three window tiers legible front+opposite; right/back windows now on notch walls, leg east/back walls and front-range right wall as flat strip panels, none in L notch. Corner entry with stacked Churrigueresque surround, arch light and balcony at front-left corner replaces generic centre surround; tripartite casements with shutter panels, photo chimneys, cornice brackets on two faces. Light stucco/red tile/dark glass palette, accent dark glass only. Named footprint dist 2.5 m, shrink 0.96.

Regression / detail check: vs stage-3: floating notch windows and misplaced entry fixed with evidenced features; openings regular, shards painter-sort; chimneys/brackets documented, no unevidenced dormer/signage.
