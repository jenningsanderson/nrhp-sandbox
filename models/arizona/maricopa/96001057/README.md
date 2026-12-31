---
nrhp_ref: '96001057'
name: Bartlett, Samuel L., House
state: arizona
county: maricopa
city: Phoenix
address: 325 W. Northern Ave.
gers_id: cad28b26-d985-4c58-a9ef-a942318436a9
overture_version: 1
status: finished
held_reason: null
lon: -112.08087633
lat: 33.55319108
eave_height_m: 4.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001057
sculpt: sculpt.py
anchor:
  lon: -112.08087633
  lat: 33.55319108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b89388f02f055cc06bf46a80d2c64040a051baf42f055cc07f2f8507cdc640404e452a8c2d055cc0afb321ffccc640404e452a8c2d055cc093020b60cac640407369fcc22b055cc0c286a757cac640407369fcc22b055cc04f779e78cec640407383a10e2b055cc07ffb3a70cec640408bc56f0a2b055cc00c207c28d1c64040ba15c26a2c055cc00c207c28d1c64040ba15c26a2c055cc0e38c614ed0c64040302c7fbe2d055cc0e38c614ed0c64040302c7fbe2d055cc06bf46a80d2c64040b89388f02f055cc06bf46a80d2c64040
  bbox:
  - -112.081052
  - 33.55305
  - -112.080752
  - 33.553299
publishable: true
footprint_problem: complex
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

# 96001057 — Bartlett, Samuel L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, round-2 fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1929 Samuel L. Bartlett House, 1-1/2-story Craftsman Bungalow frame narrow clapboard, medium-pitch hipped asphalt roof, flat roofs over rear additions, eaves project ~2ft exposed rafters, 3/4-length front porch on four wood pillars, three-window attic dormer centred on facade, original brick chimney offset rear of ridge, gable trellis/louvered openings.

## Match decision

Chosen GERS `cad28b26-d985-4c58-a9ef-a942318436a9` v1, score 36.2, dist 3.8 m,
area 493.7 m². footprint 494m2 includes flat-roof rear additions; modelled historic hip-roof bungalow + rear flat range within footprint
Anchor = footprint ring vertex-mean (-112.08087633, 33.55319108), never the NRHP point
(-112.08071159999997, 33.55318031300004). Model centre offset (3.18, -0.65) m in the uv frame;
model bbox kept within the footprint bbox (shrunk to documented dimensions where
the footprint is merged/replacement, flagged identity_held above).

## Model / stages / palette / heights

1. Massing: documented 14.0×11.0 m main range (u at 0°, front at +v),
   roof form per nomination, secondary ranges roofed with valleys at junctions,
   walls/roofs panelized ~1.5–1.8 m.
2. Openings/features: flat dark strip-panel openings (proud, trim backing,
   sub-panels ≤1.1 m) in dense rhythm on front, sides and rear; open colonnade
   porch where documented; no invented chimneys/dormers/signage.
3. Refinement: cornice/frieze band, documented chimneys/dormers only (chimney
   tops within total height), gable ventilators/vigas/balcony where documented.

Palette WALL [0.86, 0.8, 0.66, 1] texture `clapboard` (documented material colour, encoded
via `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`),
ROOF [0.3, 0.28, 0.26, 1], ACCENT dark glass only [0.07, 0.09, 0.11, 1]. Flat roofs pale inset;
terracotta only where clay tile documented.
Heights eave 4.0 m / total 7.0 m from nomination dimensions/form and photo
proportion. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy; identity caps stand): front/side/rear 3 regular bays (0.85m); 3/4 front porch offset with four pillars, centred enlarged three-window attic dormer, exposed rafter tails; complex identity cap stands.
   Sub-panels ≤1.1 m, no opening overlaps; wall colour retained via
   `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`.

6. Stage-6 round-2 fix (re-judge largest discrepancy: centred three-window attic dormer reads offset/weak): dormer rebuilt centred on the facade/ridge centreline (OU), 3.6 m wide with front wall flush with the facade plane, cheeks back into the hip slope, gable roof to 6.55 m, eave/sill bands and three discrete 0.72 m attic windows centred at OU-1.15/OU/OU+1.15; plus documented depth — exposed rafter tails on both sides, gable trellis/louvered panels with slats on both ends, dark brick chimney shaft with cap offset rear of ridge, four square porch pillars with capitals under a continuous beam and deck fascia, foundation band. Wall colour retained via `write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`; `rounds/stage-6.gltf` = candidate. Complex footprint (rear additions) cap unchanged; no GERS/footprint/anchor change.

## Judge reviews

# Judge — 96001057 (az8-13 Maricopa, independent judge, did not sculpt)

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: 3/4 front porch on four pillars and centred three-window attic dormer weak/misplaced in render
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied.

## Critique (NPS Section 7 + Photos in cache-az8-13 vs candidate render; palette/wall colour encoded in sculpt.py/README)
Medium-pitch hip bungalow, rear flat-roof range, offset brick chimney and clapboard/asphalt palette match. Score36.2 dist3.8m but 494m2 footprint includes rear additions. Exposed rafters/trellis/louvered gable openings generic; openings X-irregular.

## Regression / detail check
Stage-3 candidate vs stage-1/2 rounds: no stage-5 fix yet. Openings are flat dark strip/X-triangulated panels — regularity/bay rhythm checked against evidence; where denser or more irregular than documented sash/doors, openings capped. Silhouette details checked (porch/veranda, dormers, chimneys, ventilators, turret/dome/parapet/vigas/balcony as applicable); no invented signage, statues or spires found. Complexity without evidence noted above rather than rewarded.

## Re-judge (stage-5 candidate=rounds/stage-5.gltf vs cache-az8-13 NPS Section 7/Photos; wall colour encoded; regression vs stage-3)
Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Centred three-window attic dormer still reads offset/weak in render; 494m2 footprint includes rear additions
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer.

Critique: Front/side/rear regularized to 3 bays, 3/4 porch four pillars and exposed rafter tails emphasized, dormer enlarged; medium-pitch hip bungalow, rear flat range, offset chimney and clapboard/asphalt palette retained. No regression vs stage-3, but dormer placement/legibility keeps features at 3, mean below bar. Openings remain flat dark panels (X is render triangulation); judged on count/rhythm/regularity, not invented sash detail. No invented signage/statues/spires; silhouette details (porch/veranda, dormers, chimneys, turret/balcony/vigas/parapet as applicable) checked against NPS evidence.

## Re-judge (stage-6)
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: 494m2 footprint includes rear flat-roof additions, so historic bungalow is modelled within a complex footprint
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied. Separate re-judge, not sculptor/judge/fixer. Candidate verified byte-identical to rounds/stage-6.gltf; wall baseColorFactor [0.86,0.8,0.66,1] encoded in candidate (clapboard), roof asphalt grey.

Critique: Stage-6 fixes the stage-5 largest discrepancy: three-window attic dormer rebuilt centred on facade/ridge centreline (OU), 3.6m wide, front flush with facade, cheeks into hip slope, gable roof with eave/sill bands and three discrete centred windows — legible in render above hip roof vs Section 7 centred dormer. Documented depth added: exposed rafter tails both sides, gable trellis/louvered slatted panels both ends, dark brick chimney shaft+cap offset rear of ridge, four square porch pillars with capitals under continuous beam/deck fascia (3/4 porch), foundation band. Medium-pitch hip bungalow + rear flat range and regular 3-bay openings retained. Regression/detail vs stage-3/5: no massing regression, openings regular (X is render triangulation, judged on count/rhythm), no invented signage/statues/spires; dormer/chimney/porch silhouette checked against NPS evidence. Features raised 3→3.5; complex footprint cap holds footprint at 3.5.
