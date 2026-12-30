---
nrhp_ref: 1311033
name: Winnemucca Hotel
state: nevada
county: humboldt
city: Winnemucca
address: 95 S. Bridge St.
gers_id: 7020e601-3eac-48c5-b0c5-45497f540c89
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.73834431428573
lat: 40.97428752142857
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000471
anchor:
  lon: -117.73834431428573
  lat: 40.97428752142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000049b48938426f5dc00e96fb2eb67c444001eb820b436f5dc0c1d0d9b8b47c44406ebeb623416f5dc075c93846b27c44402629fa8d406f5dc0c2042450b37c4440563a692b406f5dc08dc34fd2b27c4440a4085f4e3f6f5dc0a4ffe55ab47c4440aa9784b03f6f5dc0d940bad8b47c44405d59fd6c3f6f5dc091048651b57c4440868d57c5406f5dc0f6679a0bb77c44409da1139d406f5dc06104e852b77c4440089a852c416f5dc0b4e89d0ab87c4440e41c2be7416f5dc00e4e44bfb67c4440c0e78711426f5dc0d8f2caf5b67c44405b1f7b62426f5dc0d83a8265b67c444049b48938426f5dc00e96fb2eb67c4440
  bbox:
  - -117.7384671
  - 40.9741905
  - -117.7382389
  - 40.9743665
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000471 — Winnemucca Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Winnemucca Hotel (1863-1920s, four sections), 95 S Bridge St, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (Photos 1-3). Earliest 1863 section 2.5-story frame, stone foundation, composition siding over shiplap, medium-pitched end-gabled roof boxed eaves, double-hung windows, inset east-corner entrance; 1872 two-story red-brick north section, hipped roof, second-story bay windows at each end, central entrance; 1875 adobe/stucco two-story rear section facing First St, flat roof, evenly spaced double-hung, handball-court rear wall above roofline with painted sign (lettering not modelled); late-1920s two-story red-brick section, flat roof behind false front, central entrance. Vernacular commercial.

## Match decision

Chosen 7020e601 (199 m2, point-in, score 90) BUT flagged fragmented: four-section hotel is far larger than 199 m2 / 16.8x15.0 m frame extents; model compresses four sections into fragment extents, absolute size provisional, footprint fit low. Rejected Riverside Grocery 77689ff6 by name. Anchor unverified.
Anchor = footprint ring vertex-mean (-117.73834431428573, 40.97428752142857),
never the NRHP point [-117.73833412999994, 40.97425638300007]. Footprint 198.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 10.4 m. Eave 6.8/ridge 10.4 m from Photos 1-3 proportion (2.5-story gable); Overture height 4.0 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: four sections compressed in 199 m2 fragment): projecting capped end bay windows with side lights, stepped false front + cornice, taller handball-court rear wall with sign panel, frame siding courses and adobe/stucco rear face separated from brick sections, section-divider pilasters. Footprint remains a flagged fragment (too-small); full four-section re-match still owed, anchor unverified. Regression: extents unchanged, regular openings kept. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 05000471 Winnemucca Hotel

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3.5/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Four documented sections are compressed into a 199 m2 fragment footprint; bay windows, false front and handball-court rear wall/sign barely read as distinct sections.
footprintProblem: too-small

## Assessment
Gabled/hipped/flat roof mix, two-story regular double-hung rhythm and entries present, but single brick palette loses frame/adobe/stucco section contrast.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Re-match/assemble full four-section footprint (or flag fragment honestly in index); separate section volumes/materials, add end bay windows, false front and rear court wall.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 2.5/3/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Four sections remain compressed into the 199 m2 fragment (21.2x21.2 m model extents); in depth renders the gabled/hipped/flat masses merge into a near-square brick block, end bays/false front/handball wall read only as thin edge elements, and the stage-5 adobe/stucco rear face covers the rear double-hung windows, leaving a blank rear wall.
footprintProblem: too-small

Assessment: Projecting capped end bays, stepped false front/cornice, handball-court wall/sign panel, frame siding courses, adobe rear face and divider pilasters are present in geometry, and front/side openings are regular. But a single brick WALL/texture still dominates the frame and adobe sections, so section contrast is weak against Photos 1-3 and Section 7.
Regression/detail check vs stage-3: No irregular/overlapping openings; regression is the blank rear elevation from the covering adobe face and unchanged fragment extents. Silhouette: false front and court wall are present but too thin/small to identify; no spire/statue confusion.
