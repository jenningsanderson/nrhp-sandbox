---
nrhp_ref: 75001112
name: Micca House
state: nevada
county: humboldt
city: Paradise Valley
address: Bridge St.
gers_id: 461aba54-0c5f-412c-8260-99c47aa5ef02
overture_version: 2
status: finished
held_reason: null
lon: -117.53249975
lat: 41.49297955
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001112
anchor:
  lon: -117.53249975
  lat: 41.49297955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002684b30012625dc0c299a95a1cbf44407d72b96617625dc05e08837c1abf4440422cf6f216625dc0063fbb8d17bf4440eb3df08c11625dc06ad0e16b19bf44402684b30012625dc0c299a95a1cbf4440
  bbox:
  - -117.5326783
  - 41.4929063
  - -117.5323212
  - 41.4930528
publishable: true
footprint_problem: unsure-match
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
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001112 — Micca House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Micca House (first stage 1880), Bridge St, Paradise Valley. Evidence: NPS Text Description + Photos pp.1-6 viewed (1974, NW fronting Bridge St, SW across Cottonwood Creek). Two-story adobe/plaster (exposed adobe, south wall frame/shingle above basement), rubble native-stone foundation/basement, granite ice-storage room, pitched wood-shingle roof, covered walk once over street walk and west beer-garden side, six chimneys (one fallen), stone creek wall with granite steps (site, not modelled), meat market/store/post office/bar first floor, bedrooms/apartments above; photo shows central front gable, two-story porch/balcony with turned posts and railing, 'MICCA' bar sign (lettering not modelled), single-story side wings.

## Match decision

Assumptive flagged: chosen 461aba54 (288 m2, 12.1 m, score 27.9) nearest footprint, 28.2x10.2 m in frame converging with long two-story block+wings; rejected named Santa Rosa Ranger District / Paradise Valley Post Office by name/distance. Anchor unverified.
Anchor = footprint ring vertex-mean (-117.53249975, 41.49297955),
never the NRHP point [-117.53262308999996, 41.49279947300005]. Footprint 287.9 m2,
dist 12.1 m, score 27.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4/ridge 9.2 m from 1974 photo proportion (two stories+balcony); Overture height 3.2 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 75001112 Micca House

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Assumptive match (27.9, 12.1 m) and single stucco palette flatten adobe/plaster, stone basement and shingle south wall; balcony/sign simplified.
footprintProblem: unsure-match

## Assessment
Long two-story block with central gable, side wings, two-story porch/balcony, five chimneys and regular openings match 1974 photo description; 28.2x10.2 m extents converge.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Optional: verify footprint identity, differentiate stone basement/adobe/shingle walls, turned posts/railing.
