---
nrhp_ref: 80002467
name: Record, W. C., House
state: nevada
county: humboldt
city: Winnemucca
address: 146 W. 2nd St.
gers_id: dc428d15-d39a-49fe-9fc9-6389d0d765bf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.73773386
lat: 40.973108939999996
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002467
anchor:
  lon: -117.73773386
  lat: 40.973108939999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000031b1f9b8366f5dc0fa48a5338b7c4440bb9dd89e346f5dc05ea6817a8e7c4440fd5bb862356f5dc0349765998f7c4440c7e93587356f5dc0abb35a608f7c4440dec9a7c7366f5dc0aa094735917c4440b47570b0376f5dc0ecfe0cca8f7c44401ffbb4e5376f5dc0fe971018907c44403668f9cb386f5dc0938b31b08e7c44406c7e575f386f5dc0b11aa6118e7c44402bebed85386f5dc0d53840d58d7c444031b1f9b8366f5dc0fa48a5338b7c4440
  bbox:
  - -117.7378416
  - 40.9729981
  - -117.7375867
  - 40.9731814
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002467 — Record, W. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

W. C. Record House (1874, enlarged 1879, enhanced 1886-99), 146 W 2nd St, Winnemucca. Evidence: NPS Text Description + Photos pp.1-6 viewed (1980, looking NW/N/E). Vernacular Gothic Revival two-story frame, originally 46x50 ft, 1x8 shiplap (vinyl over), double-hung 2/2 west, 1/1 south, heavy double doors frosted glass+transom, gable roof, wall dormers E/W with gingerbread vergeboard, hip knob/finial, 1879 two-story east addition lava-stone foundation, bay window east 1/1, added south front door with Tuscan porch spanning addition (four double + two half columns), front gable cutting main gable with diamond/fishscale shingles south gable, north bay colored glass, shutters, south balconet.

## Match decision

Assumptive flagged: chosen dc428d15 named 'Desert Mountain Surveying' (222 m2, 14.4 m, score 25.6) nearest footprint, current office use consistent with nomination rehabilitation; 21.1x20.2 m frame extents vs 46x50 ft original+addition. Rejected Buckaroo Broadcasting a3718e03 by name. Anchor unverified.
Anchor = footprint ring vertex-mean (-117.73773386, 40.973108939999996),
never the NRHP point [-117.73784770599997, 40.97326858900004]. Footprint 221.7 m2,
dist 14.4 m, score 25.6, sources ['OpenStreetMap'],
name Desert Mountain Surveying. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.8 m. Eave 6.2/ridge 9.8 m from 1980 photo proportion (steep Gothic gables, balconet); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: invented east glass wall, oversized dormer towers): east bay shrunk to a capped bay window with regular sash + side lights, wall-dormer argument bug fixed (height 13.9->10.1 m), shutters, balconet brackets, gable finials and gingerbread vergeboard brackets added. Footprint identity still unsure-match/assumptive, anchor unverified. Regression: plan extents unchanged, openings regular. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 80002467 Record, W. C., House

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: East elevation is an invented full-height glass wall and wall dormers read as oversized steep towers; gingerbread vergeboard, bay window, shutters and balconet do not read.
footprintProblem: unsure-match

## Assessment
Two-story frame massing, cross gables, south Tuscan porch and chimney present; footprint is nearest assumptive trace named for a later office use, extents exceed 46x50 ft original.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Replace glass wall with documented bay window/1/1 sash, shrink dormers to wall dormers with vergeboard/finial, add shutters/balconet, verify identity.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Tuscan porch still reads as a solid enclosed block (solid porch sides remain) hiding the double/half columns, wall dormers and gingerbread vergeboard barely read, and the assumptive footprint identity (named for later office use, 14.4 m, score 25.6) is unverified.
footprintProblem: unsure-match

Assessment: East glass wall is gone: capped bay window with regular sash/side lights, height corrected 13.9 to 10.1 m, cross gables, shutters, balconet with brackets, finials and vergeboard brackets added. White clapboard/dark roof palette matches the 1980 photos; two-story frame massing and regular 1/1-2/2 rhythm are present.
Regression/detail check vs stage-3: Openings regular, no glass-wall regression; porch enclosure is the main detail failure. Dormer/finial silhouettes are small but not tower-like as at stage 3.
