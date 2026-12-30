---
nrhp_ref: 06001187
name: Spalding--Gunn House
state: montana
county: Lewis and Clark
city: Helena
address: 433 Clarke St.
gers_id: b494e79f-556e-48d7-9cb5-3283f9978dca
status: finished
publishable: true
held_reason: null
lon: -112.04475221
lat: 46.58943023
eave_height_m: 2.71
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001187
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04475221
  lat: 46.58943023
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000a000000e8c2a3e8dc025cc0b8ff6dbb754b474017ceda12de025cc041e378f4754b4740a00d0a94de025cc0d225d2ec704b47401dbcc0f6dd025cc0e4349fce704b4740fa6f140fde025cc0dfed30dc6f4b4740cbc39d66dc025cc00e16a98b6f4b4740d1b1834adc025cc03d0ad7a3704b4740489dcab3dc025cc09d4022b7704b4740ad4ece50dc025cc03b12d495744b4740e8c2a3e8dc025cc0b8ff6dbb754b4740
  bbox:
  - -112.0448351
  - 46.5893416
  - -112.0446955
  - 46.5895372
  index_anchor_offset_m: 1.47
---

# 06001187 Spalding--Gunn House — sculpting candidate (rebuild from scratch)

433 Clarke St., Helena. Candidate only; models-by-gers/index untouched.
TEXT ONLY: Photos PDF is NPS not-yet-digitized placeholder; colours inferred.

## Evidence (index.yaml + old docstring)
- "two-story (not including unfinished attic) asymmetrical structure composed of brick
  and granite on the first story and v-groove channel siding on the second story"
  (single wall texture; granite strip/water table modeled, siding not separable).
- "roofline is a hipped central roof and protruding, pedimented gabled bays on the
  north, east and west sides"; "hipped roof bay 'tower' extends diagonally to the
  northeast adjacent to the front porch" (axis-aligned approx, flagged).
- "one-story front porch, four turned wooden columns", sawn brackets, 15 steps
  (simplified flight); Craftsman beveled-glass window right of front door.
- "eastern bay and the tower bay each have a center picture window topped by a
  full-width stained glass transom"; "Three pedimented gables, each with a trio of
  Gothic-style windows and fish scale shingles".
- Rear two-story shed addition; 1946 concrete-block garage west front omitted
  (non-contributing).

## Materials
Painted soft-brick texture, granite/cream trim, dark roof + fishscale pediments,
dark stained-glass accent. Colours inferred, no photo evidence.

## Anchor / footprint
GERS b494e79f-556e-48d7-9cb5-3283f9978dca, anchor (-112.0447522, 46.5894302) verified.
Frame -7.9 deg; footprint 10.7x21.6 m local x[-5.57,5.14] y[-9.19,11.17] merges house,
porch, rear addition and likely NW garage — model is house+porch+tower+rear addition
inside it, garage omitted. Heights eave 6.6/total 9.0 inferred (ML eave 2.71 rejected).

## Stages / improvements
1. Massing: hipped main, east gabled bay, NE tower bay, rear addition, porch deck.
2. Openings: 4-column porch, picture windows, Gothic trios, doors, rear windows.
3. Refinement: granite bands, stained transoms, fishscale pediments, brackets, chimney.

## Gaps
Text-only; bay/porch dimensions interpreted; diagonal tower axis-aligned; second-story
siding vs first-story brick not separable in one wall material.

## Judge reviews

# JUDGE - 06001187 Spalding--Gunn House (tranche C)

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
Footprint 3.5 | Massing 3 | Openings 3.5 | Detail 3 | Mean 3.250
Hipped main + gabled bays + porch present, but NE tower bay, Gothic trios, picture windows/transoms and story material split read weakly; rear addition dominates.

## Sculptor-claim check (after blind scoring)
Text-only label correct; merged footprint (house+porch+addition+likely garage) and axis-aligned diagonal tower flagged.

## Stage-4 largest fix
Stage-4 (judge_stage4.py -> candidate-judge.gltf): enlarged tower/east picture windows+stained transoms, Gothic trios, granite story strip, porch brackets. Massing/detail +0.5.

## Final verdict
Final scores F/M/O/D: 3.5 / 3.5 / 3.5 / 3.5 = 3.50
**PASS after stage-4 fix (borderline)**
