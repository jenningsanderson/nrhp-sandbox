---
nrhp_ref: 06000109
name: Federal Building and Post Office
state: nevada
county: churchill
city: Fallon
address: 90 N. Maine St.
gers_id: d4905fbc-c62c-48f6-803a-cad97b188483
overture_version: 4
status: finished
held_reason: null
lon: -118.77667031666665
lat: 39.47594383333333
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000109
anchor:
  lon: -118.77667031666665
  lat: 39.47594383333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006e8ac745b5b15dc0fd659c2befbc4340cca0359ab7b15dc03e271829efbc434078a2da96b7b15dc065016e71e8bc4340cdc01259b5b15dc02440f273e8bc43406280e959b5b15dc0d6123ccfe9bc4340eb973e2ab4b15dc0ff91e9d0e9bc4340b6f7a92ab4b15dc03a90f5d4eabc43408c4d863eb3b15dc0cf4fccd5eabc434057adf13eb3b15dc02248ef65ecbc43404bb7802bb4b15dc0f8c84164ecbc43401517ec2bb4b15dc0456051b6edbc4340a32a5c45b5b15dc0b0a07ab5edbc43406e8ac745b5b15dc0fd659c2befbc4340
  bbox:
  - -118.7768312
  - 39.4758436
  - -118.7765652
  - 39.4760489
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000109 — Federal Building and Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Federal Building and Post Office (1928-29, Wetmore/Simon), 90 N Maine St, Fallon. Evidence: NPS Text Section 7 read in full; Photos PDF NOT digitized (1 p. placeholder), no Mapillary used - text is bay-by-bay complete. Two stories on raised basement, one-story rear (east) el with covered loading dock/ramp, red brick common bond, nearly flat parapet roof asphalt, limestone water table/sills, terra-cotta dentil cornice between floors and parapet cornice, west facade five bays with projecting end bays, three central arched openings with keystones/roundels, 6/12 sash, U.S. POST OFFICE inscription (not modelled), paired 6/6 second floor, north/south three bays, east el triple 9/9 windows and loading doors with canopy, brick vent stack NE.

## Match decision

Chosen d4905fbc (378 m2, point-in, score 90, ML); outline shows main block west + rear el east, converging with Section 7 plan. Duplicate-GERS note: same GERS appears as candidate for Maine Street Historic District 100004098 (district, not sculpted) - no duplicate model. Anchor = ring vertex-mean.
Anchor = footprint ring vertex-mean (-118.77667031666665, 39.47594383333333),
never the NRHP point [-118.77663812999998, 39.47594598300003]. Footprint 378.0 m2,
dist 11.0 m, score 59.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.4 m. Eave/parapet 8.6, vent stack 9.4 m from two-story+raised-basement form; Overture height 7.4 m noted as ML eave approx.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 06000109 Federal Building and Post Office

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3.5/4/4 = 3.90
Verdict: PASS
Largest discrepancy: Dentil cornices, limestone trim and inscription are simplified/pale; photos not digitized so judged on Section 7 bay-by-bay text only.
footprintProblem: none

## Assessment
Two-story brick main block plus one-story rear el/loading canopy, five-bay west front with projecting ends, three arched openings/roundels, paired upper sash and vent stack read; footprint plan converges.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Optional: strengthen terra-cotta dentils, water table/sills, keystones and loading dock/ramp.
