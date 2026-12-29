# JUDGE - 00000873 Wick--Seiler House (tranche C)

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
Footprint 1.5 | Massing 3.5 | Openings 4 | Detail 3.5 | Mean 3.125
Form itself good: low hip, N bay, E projection, kitchen leg, hip porches, arched windows, dentils. Footprint/anchor fails outright.

## Sculptor-claim check (after blind scoring)
SCRUTINY: index GERS 9ea0efbd footprint bbox 9.2x8.7m, anchor verified=False, widthRatio 1.459 depthRatio 3.128, model bounds 14.31x19.8m. Sculptor claim it is a 516 N. Raleigh garage rectangle 22m south, house GERS 1adbf887 not in registry/cache, dims inferred (main 10x10m) - consistent with anchor registry + bounds; not independently re-fetched here. Candidate rooted on wrong anchor.

## Stage-4 largest fix
No geometry fix can cure wrong anchor; iteration-4-judge.png labelled HOLD. Coordinator must rematch to house footprint, re-anchor, re-verify bounds before any publish. Do NOT publish candidate or candidate-judge (none made).

## Final verdict
Final scores F/M/O/D: 1.5 / 3.5 / 4 / 3.5 = 3.125, footprint <3
**FAIL / HOLD - rematch required**
