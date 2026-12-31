---
nrhp_ref: '91000900'
name: Matus, Antonio, House and Property
state: arizona
county: pima
city: Tucson
address: 856 W. Calle Santa Ana
gers_id: e3d34c64-909a-48cb-b990-4294d62ba4a7
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest, yard features excluded'
lon: -110.98592278
lat: 32.24811648
eave_height_m: 2.7
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000900
sculpt: sculpt.py
anchor:
  lon: -110.98592278
  lat: 32.24811648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4edd0b018bf5bc02bf46679c31f4040586254081abf5bc05b780371c31f40407cdc12141abf5bc0e51fc720c11f404017d522a218bf5bc02ce63114c11f4040c4edd0b018bf5bc02bf46679c31f4040
  bbox:
  - -110.9859667
  - 32.2480798
  - -110.9858785
  - 32.2481529
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest, yard features excluded'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000900 — Matus, Antonio, House and Property

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. c.1926 Yaqui adobe house, original three-room core 26x14.5ft, 8ft walls, low-pitch gabled hewn-timber roof, plastered adobe/masonry, flat-roofed masonry additions: bedroom SW, closet NW, enclosed porch, east hall/storage; walled yard/shrines not modelled.

## Match decision

score 36.9 dist 3.1m area 63.6m2; 8.3x8.1m fits core+additions, margin 3.9 over 33.1m2 outbuilding; identity_held assumptive. Chosen GERS `e3d34c64-909a-48cb-b990-4294d62ba4a7` v1, score 36.9, dist 3.1 m,
area 63.6 m², sources ['OpenStreetMap']. Anchor = footprint ring vertex-mean
(-110.98592278, 32.24811648), never the NRHP point (-110.98599870999999, 32.248105020000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.2×8.0 m modelled block on footprint axes
   (u at 180°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3/3/4/3, assumptive-identity cap noted): denser openings placed on actual core/addition walls (porch door + windows, east-addition window, 4 core rear windows, side windows), core vs flat additions differentiated (addition parapet band, seam pilaster, wood vigas at seam; flat addition roofs pale inset). Yard/shrines remain excluded. Regression vs stage-3: gabled core/flat additions massing unchanged.

Palette wall [0.85, 0.78, 0.64, 1] / roof [0.46, 0.36, 0.26, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 2.7 m / total 3.9 m — Eave 2.7m (8ft walls documented)/total 3.9m low gable.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 91000900 Matus, Antonio, House and Property

Scores: 3.5/3/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: core-plus-additions massing is generic: gabled core and flat additions merge into one block and openings are sparse/inferred; yard/shrines excluded
footprintProblem: none

## Critique
Assumptive nearest footprint (36.9, 3.1 m, margin over outbuilding) capped at 3. Low gable over the adobe core, flat-roofed south/east additions, plastered-adobe palette and 8 ft wall height follow Section 7. Enclosed porch/addition divisions and door/window placement are only loosely legible; walled yard and shrines not modelled.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: openings regular, dark glass; bowties painter-sort. Flat addition roofs pale inset, gable intact; no unevidenced chimney/dormer/signage. Porch is enclosed mass, attached.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: walled yard and shrines are excluded and core/addition openings remain inferred and oversized for the adobe house
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Denser openings now sit on actual core/addition walls and the core vs flat additions are differentiated by parapet band, seam pilaster and wood vigas, improving legibility in both views. Low gable over the adobe core, flat-roofed additions, plastered-adobe palette and 8 ft wall height follow Section 7. But the defining walled yard/shrines are still absent, window scale/placement is inferred, and the assumptive nearest footprint cap (3) is unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3 massing unchanged, openings denser without irregular overlap; bowties painter-sort. Flat addition roofs pale inset, gable intact; no unevidenced chimney/dormer/signage.
