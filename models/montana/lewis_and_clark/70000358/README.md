---
nrhp_ref: '70000358'
name: Kluge House
state: montana
county: Lewis and Clark
city: Helena
address: 540 W. Main St.
gers_id: 95eeca2a-095b-43b9-9284-6133eba8870c
status: finished
publishable: true
held_reason: null
lon: -112.0479728
lat: 46.581052799999995
eave_height_m: 5.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000358
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0479728
  lat: 46.581052799999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000508d976e12035cc082c64ca25e4a4740ecfb709010035cc0a568e55e604a4740a41b615111035cc015a8c5e0614a474008ad872f13035cc0c381902c604a4740508d976e12035cc082c64ca25e4a4740
  bbox:
  - -112.048046
  - 46.581013
  - -112.047886
  - 46.581112
  index_anchor_offset_m: 1.24
---

# 70000358 Kluge House — sculpting candidate (rebuild from scratch)

540 W. Main St., Helena. Candidate only; models-by-gers/index untouched.
PROVISIONAL match, low confidence — footprint identity needs coordinator review.

## Evidence (index.yaml + old docstring)
- "small rectangular building consists of hewn-log construction having halved cornering
  on the first floor"; "foundation of native stone, topped by a second floor having an
  open timber frame with a system of cross-bracing with brick infilling";
  "gable roof made of wood shakes"; Silesian half-timber construction.
- Photos (per docstring): steep shingle gable, wide eaves, single tall upper window
  centered in each gable end, dark X-bracing, boarded openings (abandoned/fire-gutted
  at nomination), small brick chimney near ridge, one-story shed lean-to across base of
  north (NE) gable end.

## Materials
Brick-infill wall texture, dark timber/log accent strips, brown shake roof, cream trim
(stone foundation approximated with trim — writer material limit).

## Anchor / footprint
GERS 95eeca2a-095b-43b9-9284-6133eba8870c, anchor (-112.0479728, 46.5810528) verified
against footprint, but match itself provisional. Frame rotated 33.9 deg (long axis NE);
footprint 10.53x6.28 m local x[-4.2,6.33] y[-2.49,3.78]. FOOTPRINT MISMATCH: rectangle
excludes NE lean-to; lean-to built proud to x=8.1, flagged.

## Stages / improvements
1. Massing: foundation, two stories, steep gable, lean-to.
2. Openings: gable-end tall windows, upper windows, boarded log openings, lean-to door.
3. Refinement: log strips, halved-cornering log ends, X-brace panels, timber bands, chimney.

## Gaps
Heights photo-proportioned (eave 5.3, ridge 8.3; no Overture height). Long-side window
counts partly inferred from oblique photos. X-braces are flat panels, not framed members.

## Judge reviews

# JUDGE - 70000358 Kluge House (tranche C)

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
Footprint 3 | Massing 3.5 | Openings 3.5 | Detail 2.5 | Mean 3.125
Log first story + steep shake gable + lean-to read; defining half-timber X-bracing absent in all views.

## Sculptor-claim check (after blind scoring)
Claim 'X-brace panels' false in geometry: stage-3 B.poly calls were 2-point degenerate outlines, invisible. Provisional low-confidence match; lean-to proud of footprint.

## Stage-4 largest fix
Stage-4 (judge_stage4.py -> candidate-judge.gltf): proper diagonal quad X-braces long sides + gable ends. Detail 2.5->4.

## Final verdict
Final scores F/M/O/D: 3 / 3.5 / 3.5 / 4 = 3.50
**PASS after stage-4 fix (provisional match caveat stands)**
