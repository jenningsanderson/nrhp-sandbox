---
nrhp_ref: 90000137
name: US Post Office--Winnemucca Main
state: nevada
county: humboldt
city: Winnemucca
address: 4th and Melarkey Sts.
gers_id: 2f0a13a4-1f4d-4d02-a1aa-2d51d1cb45c2
overture_version: 2
status: finished
held_reason: null
lon: -117.7348023125
lat: 40.9724492625
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000137
anchor:
  lon: -117.7348023125
  lat: 40.9724492625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000a340fa81066f5dc0f1d7648d7a7c44403e473f75076f5dc0a9af9dde7b7c444073e4373b086f5dc0155223997a7c44405be78475086f5dc0e529abe97a7c44406c0abf2f096f5dc0b0027cb7797c444019517f62096f5dc021ec6f64797c44402b07c435086f5dc02efc85c3777c4440cc43a67c086f5dc05ef6eb4e777c4440f10b546b066f5dc03be4c171747c4440b0f14f5f056f5dc00b88ff2a767c44402728ea71046f5dc0f844e8b1777c4440aa7697d5056f5dc03f8f519e797c44407ac4e8b9056f5dc0a4f89dcb797c444021938c9c056f5dc0f11f1cfd797c44401b5def48066f5dc0a3682fec7a7c4440748e4b66066f5dc0eb0088bb7a7c4440a340fa81066f5dc0f1d7648d7a7c4440
  bbox:
  - -117.7349478
  - 40.9723036
  - -117.7346463
  - 40.9725302
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000137 — US Post Office--Winnemucca Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

US Post Office--Winnemucca Main (1921, rear extension 1940, Wetmore), 4th/Melarkey Sts, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (Photos 1-3). One-story red brick Neo-classical Revival on raised basement, flat symmetrical five-bay south facade, slightly projecting central salient with circular-arched entry flanked small vertical windows, one larger window each end wing, wooden entablature dentiled cornice low parapet, flat tar roof, granite steps/landing, square granite buttresses with cast-iron lanterns, double doors+transom in pilaster architrave, roundels, soldier-course water table, side elevations with small square windows above larger, tall brick chimney rear. Now City Hall use.

## Match decision

Chosen 2f0a13a4 named 'Winnemucca City Hall' (319 m2, point-in, score 90) - current-use name for former post office, identity convergent. Anchor = ring vertex-mean.
Anchor = footprint ring vertex-mean (-117.7348023125, 40.9724492625),
never the NRHP point [-117.73474770299998, 40.97238753400006]. Footprint 319.1 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Winnemucca City Hall. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.0 m. Parapet 5.6, chimney 6.3+ m from Photos 1-3 proportion (one story+raised basement); Overture height 4.5 m noted.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 90000137 US Post Office--Winnemucca Main

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3.5/4/4.5 = 4.00
Verdict: PASS
Largest discrepancy: Parapet/dentiled entablature and raised basement are thin; granite buttresses/lanterns simplified.
footprintProblem: none

## Assessment
Flat-roof one-story brick block, arched central entry with roundels/flanking windows, end-wing and side windows, rear chimney; point-in named City Hall footprint converges.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Optional: raise parapet/cornice and basement, strengthen buttresses/lanterns and soldier-course band.
