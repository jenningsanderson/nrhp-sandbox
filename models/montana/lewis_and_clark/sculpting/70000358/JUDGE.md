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
