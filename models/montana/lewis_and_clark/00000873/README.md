---
nrhp_ref: 00000873
name: Wick--Seiler House
state: montana
county: Lewis and Clark
city: Helena
address: 729 11th Ave.
gers_id: 9ea0efbd-3ad6-4412-86c1-479ae23f4e7f
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/00000873/JUDGE.md
lon: -112.028131
lat: 46.589259
eave_height_m: 4.9
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000873
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/00000873/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.028143
  lat: 46.5892668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000a9c29fe1cd015cc092ccea1d6e4b4740a9c29fe1cd015cc016139b8f6b4b4740d3bd4eeacb015cc016139b8f6b4b4740d3bd4eeacb015cc092ccea1d6e4b4740a9c29fe1cd015cc092ccea1d6e4b4740
  bbox:
  - -112.028191
  - 46.58922
  - -112.028071
  - 46.589298
  index_anchor_offset_m: 1.26
---

# 00000873 Wick--Seiler House — sculpting candidate (rebuild from scratch)

729 11th Ave., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story, stucco-clad brick residence with a low, hipped, shake-shingled roof";
  one-story kitchen south, enclosed shed-roofed rear porch.
- "plain cornice band below the wide boxed eaves. Dentils accent the cornice";
  "primary windows are tall, arched one-over-one and double hung, both paired and singly".
- "square one-story bay with four windows on the north facade and a two-story projection
  of the south half of the east facade"; two hip-roof porches, "solid brick balustrades
  and heavy square wooden support posts", "small pediment with king's post Stick-style
  detailing"; "gray-green with sand and dark green trim"; ten-foot ceilings.
- "two-story section of the south elevation is flat and planar with no windows" (kept blank).
- 1932 garage: clapboard, gable, trifold doors east, contributing (modeled SE).

## Materials
Gray-green stucco (plain texture), sand trim, dark-green accent, dark shake roof;
brick balustrades approximated with roof material (writer limit).

## Anchor / footprint — MISMATCH, unverified
Index GERS 9ea0efbd-3ad6-4412-86c1-479ae23f4e7f is a 9.18x8.62 m garage rectangle at
516 N. Raleigh, 22 m south of the house; anchor (-112.028143, 46.5892668) is marked
verified=False in county index.yaml anchor. House footprint GERS 1adbf887-387f-498d-a7df-
2631feae4226 (OSM w833401334) is not in the anchor registry / local cache, so this
candidate is rooted on the index anchor with inferred square-plan dimensions
(main 10x10 m). Coordinator must rematch and re-anchor before publishing. Heights:
eave 7.0 / hip top 8.6 from ten-foot ceilings + photo ratio (ML 4.58/4.90 rejected).

## Stages / improvements
1. Massing: main hip block, north bay, east projection, kitchen leg, garage.
2. Openings: arched windows, hip porches, doors, trifold garage doors.
3. Refinement: dentil cornice, brick balustrades, king-post pediments, west chimney.

## Gaps
Dimensions inferred (no house footprint available); kitchen/porch/garage zone split
inferred; stenciled window insets and wrought-iron fence not modeled.


## Stage 6 fix round (2026-12-29) — rematched, candidate for judge
Latest Overture 2026-12-16.0 via STAC: house GERS
1adbf887-387f-498d-a7df-2631feae4226 (OSM w833401334) contains the
729 11th Avenue address point; former index GERS 9ea0efbd contains the
516 North Raleigh Street address point and is classed garage. Candidate
rebuilt rooted on the house polygon (211 m2, 12.1x25.7 m bbox, centroid
-112.028192,46.589465 = sculpt origin): main block + NE square bay +
two-storey east projection (south half of east facade per text; polygon
places it NE, labelled), NW and east hip porches in the recesses, south
leg split kitchen (north) / 1932 clapboard garage with east trifold doors
(south) inside the merged L polygon, blank two-storey south wall, west
chimney, dentil cornice, arched windows. Nomination text + photos read/
viewed this round. Held flag retained pending independent judge; index
and models-by-gers untouched. Gaps: kitchen/garage split point inferred
from roof break in satellite imagery; porch decks inside polygon line.


## Stage 7 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Judge items addressed: wall material now carries gray-green baseColorFactor
(was beige: WALL never reached glTF); east dentil row clipped to the real
NE-projection cornice run (y 5.4-12.3, no floating row over porch recess);
east porch pulled west inside the polygon line (deck/posts x<=5.9);
one-storey north bay given its own read (separate hip cap + sand band at
first-floor head over the north strip, four bay windows) distinct from the
two-storey east projection behind it; arched windows rebuilt as tall sash
with proud sand arch trim so they read as openings, not shards; south
kitchen/garage leg differentiated (kitchen shed roof vs garage gable +
clapboard courses + trim break at the split); brick balustrade slabs and
king-post pediments retained and thickened. Held flag retained pending
independent judge; index/models-by-gers untouched.


## Stage 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: two-panel render verifying north bay + principal facade;
strengthen fenestration; south leg roof mass oversized. Stage 8: belt
course + foundation plinths decompose the L polygon into main / NE
projection+bay / kitchen / garage zones with junction strips at x=3.8
and the kitchen-garage split y=-5; north-bay corner posts and cap ridge
trim separate the one-storey bay from the two-storey projection behind;
paired sash + sill bands strengthen N/E/W fenestration; garage gable
lowered (4.7->4.35) and kitchen roof edge trimmed so the south leg
subordinates to the main hip; solid balustrade slabs thickened on both
porches. `iteration-8.png` is a two-panel standard+opposite render.
Held pending independent judge; JUDGE.md, index.yaml and models-by-gers
untouched. Rematch evidence (house GERS 1adbf887) unchanged.

## Judge reviews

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


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration-6.png + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 db774b2ceb36f65ceca4b8342ebffd8833f9761013630484c8a8e08126e41374.
Rematch VERIFIED: 1adbf887-387f-498d-a7df-2631feae4226 (OSM w833401334, class house, 211 m2, bbox 12.1x25.7 m, centroid -112.028192,46.589465) contains the 729 11th Avenue address point; former index 9ea0efbd is class garage containing 516 North Raleigh Street. Model bounds exceed polygon by only 0.2-0.3 m per side.
Scores F/M/O/D: 3.5 / 3.0 / 2.5 / 2.5 = 2.875
Why not pass: identity/bounds now right, but candidate as rendered is beige stucco, not gray-green (wall material has no baseColorFactor; WALL colour in sculpt.py never reaches glTF), east dentil row floats in air over the porch recess and past the NE projection, east porch deck/posts stand ~1.2 m east of the polygon line in that bay, the one-storey north bay is conflated into the two-storey NE projection, and arched windows render as green shards. South kitchen/garage leg reads as one oversized roof mass; brick balustrades/king-post detail do not read.
Largest fix: apply wall baseColorFactor (gray-green), clip dentils to real cornice runs, pull east porch inside polygon, separate one-storey bay read; re-render + re-judge.
**FAIL / HOLD (rematch correct; form/detail below bar)**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 200c97f7ae1738b2fae4cd05752d6b3b4e6da98d982073eda392ce79d6c4815d.

Scores F/M/O/D: 3.5 / 3.5 / 3.0 / 3.0 = 3.250

Gray-green wall baseColorFactor now reaches glTF/render, dentils clipped, east porch inside polygon, arched windows read as openings, kitchen/garage leg differentiated by roof/courses. Single-panel render cannot verify one-storey north bay separation; main walls still large and near-blank, dentil/balustrade/king-post detail tiny, south leg roof mass oversized. Rematch to house GERS 1adbf887 stands.

Largest remaining fix: Two-panel render verifying north bay + principal facade; strengthen fenestration read.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `8a3d1e9b10f659bfac2f9bc368351e60de609341151e649c0f33666d650bc5ea`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.0, materials 3.5, footprintFit 3.5, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Two-panel render verifies main hip block, porches and differentiated kitchen/garage leg in gray-green, but main walls are still large and near-blank, arched windows read as small shards, dentil/balustrade/king-post detail is tiny, and the one-storey north bay does not separate clearly from the two-storey projection.
- Impossible / missing evidence: Dimensions/zone split inferred (no house footprint available); rematch to house GERS stands. Failure is mean.
