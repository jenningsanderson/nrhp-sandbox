---
nrhp_ref: '78003369'
name: Quartermaster Storehouse
state: arizona
county: pima
city: Tucson
address: 5479 E. Fort Lowell Rd.
gers_id: 9b81b070-1560-4993-90ef-e894f553334d
overture_version: 2
status: finished
held_reason: null
lon: -110.87658696
lat: 32.26229983
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003369
sculpt: sculpt.py
anchor:
  lon: -110.87658696
  lat: 32.26229983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005e81e84919b85bc0a1be654e972140407b4908fb1bb85bc072f8495a96214040e059cc191bb85bc0fe83a33f8f214040707610e019b85bc0bc4c5eae8f21404082caf8f719b85bc0756c4e6f90214040d6e5948018b85bc0e569aff4902140405e81e84919b85bc0a1be654e97214040
  bbox:
  - -110.8767078
  - 32.2621841
  - -110.8764955
  - 32.26243
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 78003369 — Quartermaster Storehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text not digitized; inventory: adobe/stucco, U-shaped one-story plan, flat roof with parapet, ventilation louvers, brick chimneys, wood lintels/doorframes, quartermaster storehouse for perishable goods in NW corner of U building. Evidence quality: NPS Text PDF not digitized (stub); Photos/inventory sheet viewed in cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `9b81b070-1560-4993-90ef-e894f553334d` v2, score 39.7, dist 0.3 m, area 364.6 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Identity: dist0.3m score39.7.
Anchor = footprint ring vertex-mean (-110.87658696, 32.26229983), never the NRHP point [-110.87653042799997, 32.262389416000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4×25.0 m modelled block (shrink 0.92/0.92 of footprint bbox where merged/oversize), u at 180°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.82, 0.72, 0.58, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): U side legs roofed with pale flat slabs; brick chimneys reassigned from near-black accent to roof material in brick tone and capped at total height 5.1 m; front doors centred on leg fronts, courtyard-face openings added; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.6 m / total 5.1 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 78003369 Quartermaster Storehouse (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/2.5/2.5/2.5/3 = 2.7
Verdict: HELD
Largest discrepancy: U-plan side legs roofless; documented brick chimneys render as black accent blocks overshooting total height
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence quality: Text not digitized; inventory/photo sheets only. Adobe/stucco U-shaped one-story, flat roof/parapet, ventilation louvers, brick chimneys, wood lintels/doorframes, NW-corner cellar for perishables.
- Render front+opposite: U plan and back doors/louver vents legible, flat pale roof only on rear range; side legs are open-topped shells. Side/front openings on modelled leg walls, regular, bowtie shards. Chimneys present (documented) but accent near-black material and 6.0 m height vs stated total 5.1 m; no unevidenced dormer/signage.
- Materials: tan stucco/pale roof/dark glass otherwise matches inventory. Footprint: dist 0.3 m, score 39.7, shrink 0.92, fit 3.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 4/3.5/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: inventory-only evidence (text not digitized) and 0.92 shrink keep openings generic and footprint fit at 3
footprintProblem: none

Score order: massing/openings/features/materials/footprint.

Critique: U-plan massing correct with side legs now roofed in pale flat slabs, all ranges roofed front+opposite; brick chimneys in roof material (brick tone) capped at total 5.1 m, front doors centred on leg fronts, courtyard-face openings and ventilation louvers as flat strip panels on modelled walls. Tan stucco/pale roof/dark glass palette, accent dark glass only. Dist 0.3 m, score 39.7 footprint.

Regression / detail check: vs stage-3: roofless legs and black overshooting chimneys fixed with documented features only; openings regular, shards painter-sort; no unevidenced dormer/signage.
