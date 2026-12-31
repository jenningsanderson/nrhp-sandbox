---
nrhp_ref: '74000460'
name: Velasco House
state: arizona
county: pima
city: Tucson
address: 471-475-477 S. Stone Ave. and 522 S. Russell St.
gers_id: 1f3abcdc-338c-4247-8087-087311391a05
overture_version: 2
status: finished
held_reason: null
lon: -110.97031956
lat: 32.21879729
eave_height_m: 4.6
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000460
sculpt: sculpt.py
anchor:
  lon: -110.97031956
  lat: 32.21879729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000006f70d86c1bbe5bc09f758d96031c4040d438e51b1bbe5bc04750a15f001c40403a2f04ef1abe5bc0d60a896a001c40404650ebec1abe5bc0ad5dc944001c40409f56d11f1abe5bc03541d47d001c4040f3542c231abe5bc0356fe6a1001c404087fdf9111abe5bc047acc5a7001c4040ff5e0a0f1abe5bc01299034e001c4040b83f170d19be5bc095771f91001c404094dc611319be5bc0d694bfd6001c404047cf882d18be5bc04736fc13011c40402971c22918be5bc0778c86e7001c40406b91fea817be5bc0fa3c9006011c4040184e886f17be5bc02f22403c011c40401ec6a4bf17be5bc06f055e77041c4040e0cf95ad1abe5bc0e6690aae031c4040758f6cae1abe5bc0ec9c0bc8031c40406f70d86c1bbe5bc09f758d96031c4040
  bbox:
  - -110.9704239
  - 32.2187582
  - -110.9701804
  - 32.2188863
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

# 74000460 — Velasco House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Adobe zaguan/courtyard house: originally L with two rooms+zaguan facing Stone Ave projecting east to Russell, later six rooms making U-shape; separate Russell St building; 14-15ft ceilings, flat adobe roof on vigas/saguaro ribs, fireplaces in original rooms (chimney form not documented exterior — none modelled). Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `1f3abcdc-338c-4247-8087-087311391a05` v2, score 90.0, dist 0.0 m, area 242.3 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Identity: point-in-footprint 242m2; Overture height 12.6m rejected as bogus for 1-story adobe.
Anchor = footprint ring vertex-mean (-110.97031956, 32.21879729), never the NRHP point [-110.97029686799999, 32.218872297000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×21.1 m modelled block (shrink 0.92/0.92 of footprint bbox where merged/oversize), u at 90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.82, 0.72, 0.58, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): U side ranges roofed with pale flat slabs; back doors moved onto the leg back walls and courtyard-face openings added (none across the courtyard void); photo chimney and gabled/stepped front parapet added, total height 5.7 m; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.6 m / total 5.7 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 74000460 Velasco House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 2.5/2/2/3/3.5 = 2.6
Verdict: HELD
Largest discrepancy: U-courtyard side ranges are roofless and back doors float across the courtyard opening; photo chimney/gabled parapet absent
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: adobe zaguan/courtyard house, L then U of six rooms, separate Russell St building, 14-15 ft ceilings, flat adobe roof on vigas/saguaro ribs, fireplaces; photo looking east across S. Stone shows tall narrow openings, stepped/gabled parapet profile and a chimney.
- Render front+opposite: U plan legible and front door/windows/canales present, but flat pale roof only on front range; side ranges are open-topped wall shells. Back-segment doors at t=.3/.7 float across courtyard void (bbox edge). Bowtie glazing shards; no porch (correct), no dormer/signage, but documented/photo chimney omitted.
- Materials: tan stucco/pale roof/dark glass plausible. Footprint: point-in, 242 m2, shrink 0.92, fit 3.5; separate Russell building not modelled.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: separate Russell St building not modelled; courtyard elevations remain generic
footprintProblem: none

Score order: massing/openings/features/materials/footprint.

Critique: U-plan side ranges now roofed with pale flat slabs, all ranges roofed front+opposite; back doors on leg back walls and courtyard-face openings added as flat strip panels, none across the courtyard void. Photo chimney and gabled/stepped front parapet present, total height 5.7 m; tan stucco/pale roof/dark glass palette, accent dark glass only. Point-in footprint 242 m2, shrink 0.92.

Regression / detail check: vs stage-3: open-topped ranges, floating back doors and missing chimney/parapet all addressed with evidenced features only; openings regular, shards painter-sort; no unevidenced porch/dormer/signage.
