---
nrhp_ref: '02000724'
name: Temple Emanu-El
state: montana
county: Lewis and Clark
city: Helena
address: 515 N. Ewing St.
gers_id: a1bba443-eab6-4fcb-8560-0017c169fe9c
status: finished
publishable: true
held_reason: null
lon: -112.03236787777777
lat: 46.58981124444445
eave_height_m: 5.88
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000724
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03236787777777
  lat: 46.58981124444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000390ce6af10025cc000e9f6ed7f4b47403ca06cca15025cc0f2e615f4834b4740d042024617025cc0e22b7068804b4740fd49213512025cc055698b6b7c4b474056da3dd411025cc06d63a2f77c4b4740eb6e9eea10025cc01a7fec3f7c4b474069064c3b10025cc0606d31e47d4b4740d388f43611025cc0960a2aaa7e4b4740390ce6af10025cc000e9f6ed7f4b4740
  bbox:
  - -112.0326705
  - 46.5897293
  - -112.0322407
  - 46.5899644
  index_anchor_offset_m: 8.82
---

# 02000724 Temple Emanu-El — sculpting candidate (rebuild from scratch)

515 N. Ewing St., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "imposing rectangular structure eighty-five feet by forty feet";
  "distinctive keyhole windows and a subtly pointed arch over the entry";
  "original sanctuary rose to a height of thirty feet".
- "facade is of locally quarried granite trimmed in gray and red sandstone. The sides
  are of porphyry and gray sandstone" (single wall material; trim banding suggests it).
- "asphalt-shingled, hipped roof features a clipped gable end at the rear (east)";
  west front "large, arched entry flanked by buttressed square towers", each tower
  keyhole + rose window on front and outer side.
- Copper onion domes to 70 ft "removed during the historic period" — deliberately NOT
  modeled; flat tower caps as in nomination photos.
- "north and south elevations each contain five bays, separated by squared, decorative
  buttresses"; east concrete-block addition + garage, stuccoed, pre-1953.

## Materials
Granite/porphyry stone texture, sandstone trim, red-brown stained-glass accent,
dark asphalt roof.

## Anchor / footprint
GERS a1bba443-eab6-4fcb-8560-0017c169fe9c, anchor (-112.0323679, 46.5898112) verified.
Frame -29.7 deg (long axis WNW-ESE); footprint local x[-22.57,10.2] y[-7.15,6.68].
Main block + towers west, addition/garage east inside footprint. Heights inferred:
eave 9.45, ridge 12.4, towers 11.9 (30-ft sanctuary + photo proportions; ML 5.88
rejected as eave, flagged).

## Stages / improvements
1. Massing: sanctuary hip roof + clipped gable, twin towers flat caps, east addition.
2. Openings: arched entry/window, keyhole+rose on towers, 5-bay sides x3 levels, dormer.
3. Refinement: side buttresses, sandstone banding/cornices, tower corner buttresses, steps.

## Gaps
Keyhole profile approximated with arch; stained glass flat; Hebrew inscription
(removed 1930s) and cornerstone date not modeled; addition/garage split approximate;
metal rear stair simplified.

## Judge reviews

# JUDGE - 02000724 Temple Emanu-El (tranche C)

Independent blind critical judge; sculptor 91207d39-e19f-4f52-9340-e82ad4bf1228.
Rubric (scored from nomination text/photos + renders + footprint/anchor registry
BEFORE reading sculptor README claims; z-buffer re-render used because the
painter-sorted iteration-3.png occludes windows/storefronts that exist in geometry):
Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >=3, no category <3, mean >=3.5.
No overwrite: models-by-gers/ and county index.yaml untouched; sculpt.py and
candidate.gltf untouched. Judge additions only: JUDGE.md, iteration-4-judge.png,
and where noted judge_stage4.py + candidate-judge.gltf.

## Blind scores (stage 3)
Footprint 4 | Massing 4 | Openings 4 | Detail 3.5 | Mean 3.875
Twin buttressed towers, arched entry, keyhole+rose, 5-bay sides, hipped/clipped-gable roof, rear addition read; onion domes correctly absent (removed historic period).

## Sculptor-claim check (after blind scoring)
Claims align; keyhole approximated, addition/garage split approximate - flagged.

## Stage-4 largest fix
No geometry fix; z-buffer verification render.

## Final verdict
Final scores F/M/O/D: 4 / 4 / 4 / 3.5 = 3.875
**PASS**
