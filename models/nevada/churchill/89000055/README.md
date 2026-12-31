---
nrhp_ref: 89000055
name: Harmon School
state: nevada
county: churchill
city: Fallon
address: Jct. Kirn Rd. and Harmon Rd.
gers_id: 8dc67b35-d930-4521-92eb-bd93e3094f76
overture_version: 2
status: finished
held_reason: null
lon: -118.688525
lat: 39.490264725
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000055
anchor:
  lon: -118.688525
  lat: 39.490264725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000073bf9e0a13ac5dc08c643497c0be434073bf9e0a13ac5dc0abb7616fbdbe43402806ed7a0eac5dc09fad8383bdbe43402806ed7a0eac5dc009104fc0c0be43409f4abcf20fac5dc085bb69e9c0be43408736001b10ac5dc09b61591fc5be4340fd7acf9211ac5dc012ac600ac5be4340986da7ad11ac5dc08c643497c0be434073bf9e0a13ac5dc08c643497c0be4340
  bbox:
  - -118.6886622
  - 39.4901561
  - -118.6883838
  - 39.4903907
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 89000055 — Harmon School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Harmon School (1915), Kirn/Harmon Rds, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (1989 principal/east+north elevations). One-story coursed concrete-block school, symmetrical five-bay, raised concrete foundation, intersecting gable roof projecting eaves exposed rafters, two interior brick chimneys corbelled caps, T plan (center hall, flanking classrooms, rear auditorium + 1935 two-bay frame/stucco extension), central three-bay north entrance recessed beneath projecting gable inscribed HARMON 1915 (lettering not modelled), double single-light doors flanked paired 4/4 sash, remaining 2/2 sash, iron bell lost (not modelled). Teacherage and pumphouse are separate contributing buildings, NOT modelled.

## Match decision

Chosen 8dc67b35 named 'Harmon School' (387 m2, 37.7 m, score 57.3 name convergence); T-shaped outline (main bar + north rear stem in outline coords) converges with T plan. Anchor unverified (name match, point offset).
Anchor = footprint ring vertex-mean (-118.688525, 39.490264725),
never the NRHP point [-118.68899903231447, 39.49046989737508]. Footprint 387.3 m2,
dist 37.7 m, score 57.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Harmon School. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.0 m. Eave 4.4/ridge 7.0 m from 1989 photo proportion; Overture height 2.3 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 89000055 Harmon School

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3.5/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: Exposed rafters, corbelled chimney caps and inscribed entry gable simplified; ashlar texture approximates coursed concrete block.
footprintProblem: none

## Assessment
Symmetrical five-bay one-story T plan, intersecting gables, recessed central entry under projecting gable, paired/regular sash, rear extension and named footprint converge.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Optional: exposed rafter tails, second chimney cap detail, concrete-block coursing.
