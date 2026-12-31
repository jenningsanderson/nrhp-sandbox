---
nrhp_ref: '83002362'
name: Byrne, Tom, House
state: idaho
county: lincoln
city: Shoshone
address: NE of Shoshone
gers_id: 074bf001-9d5e-4894-a772-bb520d8b1d24
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2659134
lat: 43.12894913333333
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002362
sculpt: sculpt.py
anchor:
  lon: -114.2659134
  lat: 43.12894913333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000021657a7805915cc04ea0e3fe7e9045401073ee1b04915cc0181758117f904540514b732b04915cc0ace4637781904540f8a34d7a04915cc0c426327381904540a4bcfb8804915cc07b40eac0839045400f56ad9605915cc09987a7b28390454021657a7805915cc04ea0e3fe7e904540
  bbox:
  - -114.2659661
  - 43.1288756
  - -114.2658758
  - 43.1290208
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002362 — Byrne, Tom, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story 25x31 ft house, full basement, truncated pyramidal roof close enclosed eaves; facade centred door flanked by two symmetrically-set double-hung windows, curved heads, buff-brick relieving arches/keystones, brick quoin imitation at corners, random-rubble lava walls, concrete stoop; 11x21 ft shed-roofed concrete rear addition offset right. Photo from northwest viewed.

## Match decision

Nearest footprint 21.2 m (assumptive <=25 m), L-shaped 95 m2 converging with house+rear addition (72+21 m2); other candidates 26.5 m+ are separate farm buildings, rejected. Footprint length/width distorted vs documented plan. Chosen GERS `074bf001-9d5e-4894-a772-bb520d8b1d24` v4, score 18.8, dist 21.2 m, area 95.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.265913400, 43.128949133), never the NRHP point (-114.26598764699997, 43.12920992800008).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at -87.9 degrees, 15.9x6.8 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.4 m/total 5.6 m from one-story form and photo proportion; documented 25x31 ft plan.
Wall [0.24, 0.21, 0.19, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Front orientation taken as west long face from photo; basement windows not modelled (grade). Mapillary not used - NPS sufficient.

## Stage 5 fix (after HELD stage-3 judge, mean 2.90, footprintProblem: wrong-shape)

Addition shrunk to documented 11x21 ft, offset, clear shed slope, concrete-pale with door/window; truncated pyramid square cap, close eaves; cream corner pillars replaced by alternating buff quoin blocks + dark keystones; roof lightened weathered shingle vs lava wall. Cap: wrong-shape.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002362 Byrne, Tom, House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Facade centred door flanked by arched plain-sash windows and dark lava walls read correctly; no X/star muntins. But main roof is a long-ridge hip rather than truncated pyramid, cream corner pillars exaggerate buff-brick quoin imitation, roof/wall colours merge, and the addition dominates. Footprint envelope 15.9x6.8 m vs documented house+addition plan is distorted (README wrong-shape), so footprint capped <3.

Fix instructions: 1. Shrink addition to ~3.4x6.4 m, offset right, give it a clear shed slope and concrete (lighter grey) walls. 2. Rebuild main roof as truncated pyramid with close enclosed eaves. 3. Replace solid cream corner pillars with subtle buff quoin blocks; add buff relieving arches/keystones only. 4. Separate roof colour from lava wall (lighter weathered shingle).

Scores: 3/3.5/2.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Rear addition is far too long/wide and flat-roofed vs documented 11x21 ft shed-roofed addition, distorting the 25x31 ft house plan.
footprintProblem: wrong-shape

Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Rear addition still dominates as a long block, distorting the 25x31 ft house plus 11x21 ft addition plan.
footprintProblem: wrong-shape
