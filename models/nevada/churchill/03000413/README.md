---
nrhp_ref: 786699
name: Holy Trinity Episcopal Church
state: nevada
county: churchill
city: Fallon
address: 507 Churchill St.
gers_id: c4ffd948-b23f-4aed-b9c5-fff6ff06ab74
overture_version: 2
status: finished
held_reason: null
lon: -118.77569225
lat: 39.47006165
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000413
anchor:
  lon: -118.77569225
  lat: 39.47006165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005232946ea6b15dc09d92bdef29bc43400ca6ab85a3b15dc0d3ed36b929bc43400c8fa273a3b15dc0f54718062cbc4340521b8b5ca6b15dc0c0ec9e3c2cbc43405232946ea6b15dc09d92bdef29bc4340
  bbox:
  - -118.7757832
  - 39.4700233
  - -118.7756013
  - 39.4701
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

# 03000413 — Holy Trinity Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Holy Trinity Episcopal Church (1907), 507 Churchill St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-4 viewed (church p.1, vicarage p.2, guildhall p.3, garage p.4). Frame Late Gothic Revival church, steeply pitched gable-front roof, main elevation west, one-story projecting entry vestibule with Gothic-arch double door and steep gable, vertical fixed windows flanking, metal grille in main gable, rectangular belfry with Gothic-arch openings on gable peak capped by steep gable with pent pediments, four Gothic-arch stained-glass windows each side, brick chimney south, secondary south entry with hood, hipped apse with clipped corners and small stained windows, Masonite siding, composition shingles, concrete foundation. Vicarage, guildhall, garage are separate buildings, NOT modelled.

## Match decision

Chosen c4ffd948 (119 m2, 1.3 m, score 38.7, margin 7.7); rejected 87e2f01b (302 m2, 9.0 m) and bfcef0c7 (148 m2) as vicarage/guildhall-scale neighbours; church nave footprint 15.6x8.4 m converges. Anchor = ring vertex-mean.
Anchor = footprint ring vertex-mean (-118.77569225, 39.47006165),
never the NRHP point [-118.77567345499995, 39.47001421300007]. Footprint 119.4 m2,
dist 1.3 m, score 38.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.4 m. Eave 4.6/ridge 7.4, belfry top 8.4 m from Photo 1 proportion; Overture height 5.09 m noted.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 03000413 Holy Trinity Episcopal Church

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
Largest discrepancy: South brick chimney is oversized/black and belfry is small; apse clipped corners and grille simplified.
footprintProblem: none

## Assessment
Steep gable-front nave, projecting Gothic vestibule/door, four Gothic stained windows per side, belfry on peak, hipped apse and clapboard palette match photo/text; footprint converges.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Optional: slim/lighten chimney, enlarge belfry Gothic openings/pent pediments, apse windows.
