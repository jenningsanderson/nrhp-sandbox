---
nrhp_ref: '75000169'
name: Manning Cabin
state: arizona
county: pima
city: Tucson
address: 10 mi. E of Tucson in Saquaro National Monument
gers_id: 14fb996f-961d-4d24-9c4d-1b5bf93aa84e
overture_version: 2
status: held
held_reason: 'identity_held: NRHP point 138m off, exact-name footprint chosen'
lon: -110.55463276
lat: 32.20733336
eave_height_m: 3.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000169
sculpt: sculpt.py
anchor:
  lon: -110.55463276
  lat: 32.20733336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bf2db3637ea35bc0f42911f28b1a4040008dd2a57fa35bc0957dfc4a8c1a4040d0a9752c80a35bc068f79ad4861a40408f4a56ea7ea35bc0c7a3af7b861a4040bf2db3637ea35bc0f42911f28b1a4040
  bbox:
  - -110.5546981
  - 32.2072291
  - -110.5545892
  - 32.2074064
publishable: false
footprint_problem: too-small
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
  held_reason: 'identity_held: NRHP point 138m off, exact-name footprint chosen'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000169 — Manning Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Log cabin 60x22ft, two rooms at ends with center shed/dogtrot section (later roofed, back closed with logs, front plywood-enclosed), stone chimney at one end, gable ends plaster, rock pillars at main door of large cabin. Modelled as two log end rooms + recessed enclosed center under one gable. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `14fb996f-961d-4d24-9c4d-1b5bf93aa84e` v2, score 25.0, dist 138.0 m, area 136.8 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Manning Cabin'.
Identity: name-sim 1.00 'Manning Cabin' dist138m — NRHP point offset, name/size (60x22ft) convergence.
Anchor = footprint ring vertex-mean (-110.55463276, 32.20733336), never the NRHP point [-110.55313926899998, 32.20757286500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.6×8.0 m modelled block (shrink 0.95/0.78 of footprint bbox where merged/oversize), u at -90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.42, 0.3, 0.2, 1] roof [0.45, 0.42, 0.38, 1] accent [0.08, 0.12, 0.16, 1] (wood); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Centre dogtrot door moved onto the recessed centre wall behind the rock pillars (was floating on the bounding-box front); massive stone end chimney in roof-grey stone capped exactly at total height 4.6 m; plaster gable ends in trim; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 3.2 m / total 4.6 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 75000169 Manning Cabin (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3.5/2.5/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: center dogtrot door floats on bounding-box front in front of recessed center section; stone chimney is pale trim and overshoots total height
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: log cabin 60x22 ft, two end rooms with center shed/dogtrot (later roofed, back log-closed, front plywood-enclosed), stone chimney at one end, plaster gable ends, rock pillars at main door of large cabin. Photo shows massive stone end chimney and long low gable.
- Render front+opposite: two end rooms + recessed center under one gable legible, end doors/windows on modelled walls; center door at F t=.5 floats ahead of recessed wall between rock-pillar columns. Chimney present at correct end but pale trim material, thin, to 5.4 m vs stated total 4.6 m, not massive stone. Bowtie window shards; no unevidenced dormer/signage.
- Materials: brown wood wall/grey roof/dark glass read as log cabin in palette (texture ignored by renderer); plaster gable ends not differentiated. Footprint: exact-name Manning Cabin chosen with NRHP point 138 m off (name/size convergence), shrink 0.95/0.78, fit capped 3.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 4/3.5/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: exact-name footprint chosen with NRHP point 138 m off and 0.95/0.78 shrink caps footprint fit at 3
footprintProblem: too-small

Score order: massing/openings/features/materials/footprint.

Critique: Two end rooms + recessed centre dogtrot under one long gable legible front+opposite; centre door now on recessed centre wall behind rock pillars, not floating on bbox front. Massive stone end chimney in roof-grey stone capped at total 4.6 m, plaster gable ends in trim, brown wood/grey roof/dark glass palette (texture ignored by renderer), accent dark glass only, flat strip-panel openings on modelled walls.

Regression / detail check: vs stage-3: floating centre door, pale overshooting chimney and undifferentiated gables fixed; no evidenced feature deleted, no unevidenced dormer/signage; window rhythm regular.
