---
nrhp_ref: '71000117'
name: Old Adobe Patio
state: arizona
county: pima
city: Tucson
address: 40 W. Broadway
gers_id: 9bc2a3dc-f7e2-4749-ab7a-63d045458181
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned from bogus point-in merged footprint
  to named Brown House footprint'
lon: -110.97187153
lat: 32.22075669
eave_height_m: 4.4
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000117
sculpt: sculpt.py
anchor:
  lon: -110.97187153
  lat: 32.22075669
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008617e9ea33be5bc07d5fb763451c404062c8a0c934be5bc04ead0848451c4040923534af34be5bc0c118366f411c40409e149cb033be5bc0d3832799411c4040d489bac532be5bc0fc30e7be411c404004b2327532be5bc052ff6a1f3c1c404052dc4ce031be5bc02fb3be373c1c40401107640a31be5bc0ac5ed9603c1c4040b188618731be5bc0f44d9a06451c40409e59b7e633be5bc078746db9441c40408617e9ea33be5bc07d5fb763451c4040
  bbox:
  - -110.9719719
  - 32.2205848
  - -110.9717432
  - 32.2208676
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned from bogus point-in merged
    footprint to named Brown House footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000117 — Old Adobe Patio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two adobe dwellings facing opposite streets (Broadway north, Jackson south) linked on east by rooms, wall/carriage house west enclosing central patio, 17 rooms. Broadway house: covered porch on wooden columns with curved brackets, central doorway, six double-hung windows + two panel doors on north facade. Jackson facade flush, three paneled doors with transoms, six casement windows. Both flat roofs, vigas/savinas. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `9bc2a3dc-f7e2-4749-ab7a-63d045458181` v2, score 15.5, dist 24.5 m, area 366.5 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Charles O. Brown House'.
Identity: REJECT point-in 1847m2/20.8m merged modern block and Citizen Building; choose 'Charles O. Brown House' 366m2 dist24.5m — nomination: Old Adobe Patio is the Charles O. Brown House complex.
Anchor = footprint ring vertex-mean (-110.97187153, 32.22075669), never the NRHP point [-110.97148490899997, 32.220622767000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.8×28.8 m modelled block (shrink 0.92/0.92 of footprint bbox where merged/oversize), u at 0°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.82, 0.72, 0.58, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): East/west patio-link ranges roofed with pale flat slabs behind parapets; Broadway porch given columns, curved-bracket read and viga ends; Jackson casements corrected to six; courtyard-face openings added; wall lightened to photo stucco; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.4 m / total 4.8 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 71000117 Old Adobe Patio (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3.5/3.5/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: east/west patio-link ranges have no roofs (open-topped walls) and Broadway porch is a generic full-width slab
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: two adobe dwellings facing Broadway (north) and Jackson (south) linked east, wall/carriage house west, central patio; Broadway covered porch on wood columns/curved brackets, central door, six double-hung windows + two panel doors; Jackson flush facade, three paneled doors with transoms, six casements; flat roofs/vigas.
- Render front+opposite: patio ring and open courtyard legible, front 6 windows+door and back 3 doors+8 windows approximate documented counts (back windows overcounted vs six casements). Porch attached but brackets/vigas not legible; flat pale roofs only on north/south ranges, link ranges roofless. Bowtie shards in glazing; openings on modelled walls, none floating; no unevidenced chimney/dormer/signage.
- Materials: tan stucco darker than photo's light stucco, pale flat roof, dark glass. Footprint: identity_held reassigned to named Charles O. Brown House footprint (366 m2, 24.5 m), complex patio plan simplified to ring, fit capped 3.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: identity_held reassignment to named Charles O. Brown House footprint and patio-complex simplification cap footprint fit at 3
footprintProblem: complex

Score order: massing/openings/features/materials/footprint.

Critique: East/west patio-link ranges now roofed with pale flat slabs behind parapets, so the full patio ring is roofed around a legible courtyard; Broadway porch has columns/bracket read/viga ends, Jackson casements corrected to six, courtyard-face openings added as flat strip panels on modelled walls. Wall lightened toward photo stucco; accent dark glass only. Remaining generic porch ornament and simplified complex plan keep features/massing at 3.5.

Regression / detail check: vs stage-3: roofless ranges and window overcount fixed, no evidenced feature deleted; bay rhythm regular, residual glazing shards are painter-sort artifacts; no unevidenced chimney/dormer/signage.
