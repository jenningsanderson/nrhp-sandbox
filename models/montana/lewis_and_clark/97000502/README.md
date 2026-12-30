---
nrhp_ref: '97000502'
name: Crum, William C., House
state: montana
county: Lewis and Clark
city: Helena
address: 535 5th Ave.
gers_id: b1494ac2-b34c-49ee-917a-a0fd27c6ca17
status: finished
publishable: true
held_reason: null
lon: -112.0313346
lat: 46.5857474
eave_height_m: 4.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000502
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0313346
  lat: 46.5857474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a0dd21c500025cc09f58a7caf74a4740a0dd21c500025cc0856055bdfc4a4740e198654f02025cc0856055bdfc4a4740e198654f02025cc09f58a7caf74a4740a0dd21c500025cc09f58a7caf74a4740
  bbox:
  - -112.031391
  - 46.585687
  - -112.031297
  - 46.585838
  index_anchor_offset_m: 13.79
---

# 97000502 Crum, William C., House — sculpting candidate (rebuild from scratch)

535 5th Ave., Helena. Candidate only; models-by-gers/index untouched.
Provisional tier-B match (3.8 m from footprint, road/address-number evidence).

## Evidence (index.yaml provenance; old script has no docstring — none invented)
- "1.5-story Queen Anne clapboard/shingle, stone foundation, cross-gable, N octagonal
  bay + open porch w/ classical columns, pedimented dormer, W side porch, c1910 rear
  extension"; photos: "white house, N full porch, steep cross gables, rear cottage/shed
  separate".
- Complex of 3 contributing buildings: cottage 535-1/2 + shed not in this footprint,
  not modeled. Nomination: Text/Photos PDFs via NPGallery (97000502).

## Materials
White clapboard, dark steep shingle roof, cream trim, dark glass accent; stone
foundation approximated with trim band.

## Anchor / footprint
GERS b1494ac2-b34c-49ee-917a-a0fd27c6ca17, anchor (-112.0313346, 46.5857474) verified
vs footprint. Axis-aligned rectangle 7.19x16.69 m x[-4.31,2.88] y[-6.68,10.01] rooted
as main house; north porch built slightly proud (y to 10.6) and west porch proud
(x to -5.7) since rectangle does not notch for them — flagged. Heights eave 4.6 /
total 8.3 from index (ML height 4.81).

## Stages / improvements
1. Massing: main steep gable + E-W cross gable north, rear extension, north bay.
2. Openings: north open porch (4 columns), west porch, bay windows, pedimented dormer.
3. Refinement: eave band, angled bay cheeks, porch pediment, lattice apron hint, chimney.

## Gaps
Evidence is index-summary only (no docstring/quotes in index) — fenestration counts,
porch extents and rear-extension form are inference, labeled. Octagonal bay approximated.

## Judge reviews

# JUDGE - 97000502 Crum, William C., House (tranche C)

Independent blind critical judge; sculptor 91207d39-e19f-4f52-9340-e82ad4bf1228.
Rubric (scored from nomination text/photos + renders + footprint/anchor registry
BEFORE reading sculptor README claims; z-buffer re-render used because the
painter-sorted iteration 3 occludes windows/storefronts that exist in geometry):
Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >=3, no category <3, mean >=3.5.
No overwrite: models-by-gers/ and county index.yaml untouched; sculpt.py and
candidate.gltf untouched. Judge additions only: JUDGE.md, iteration 4 (judge),
and where noted judge_stage4.py + candidate-judge.gltf.

## Blind scores (stage 3)
Footprint 3 | Massing 3.5 | Openings 3.5 | Detail 3.5 | Mean 3.375
Cross-gables, N/W porches, rear extension read; octagonal bay read as rectangle, dormer weak. Porches proud of 7.19x16.69m rectangle.

## Sculptor-claim check (after blind scoring)
Index-summary-only evidence honestly labelled; cottage/shed correctly omitted; tier-B provisional match.

## Stage-4 largest fix
Stage-4 (judge_stage4.py -> candidate-judge.gltf): octagonal bay drum + hip cap, larger bay windows, N dormer. Openings/detail +0.5.

## Final verdict
Final scores F/M/O/D: 3 / 3.5 / 4 / 4 = 3.625
**PASS after stage-4 fix**

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000502 Crum, William C., House — manual review (Tier B tranche 3/5)**

Sources: nomination Text + Photos PDFs cache-first in `conflation/batch2/cache/` (sequential fetch, 2s pauses), text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/97000502.py`, footprint-rooted via `_batch2_builder.py` helpers copied/adapted from `90001204.py`. No generic generator, no photo textures.
Packet: `models/montana/by-gers/b1494ac2-b34c-49ee-917a-a0fd27c6ca17/` (metadata.json + model.gltf). No manifest edit.

View compared: N porch/bay + cross gables vs N/NE photos.

### Iteration 1 -> 2
Render1 porch/bay on far side, cross-gable misplaced in local frame; flipped azimuth, corrected cross-gable to N portion (local x=N-S).
Renders: render1, render2 (viewed vs photos; painter-sort fan artifacts on flat roofs are render-only, glTF is double-sided).

### Remaining gaps / flags
Cottage+shed contributing not in footprint; octagonal bay simplified.

### Iteration 3 — Independent review (tranche 3, reviewer did not sculpt)
Re-read cache Text PDF, viewed cache Photos PDF pages and render2, checked REVIEW/script/metadata. Largest discrepancy fixed: Cross-gable ridge was parallel to main ridge (spike in render2); rotated to true E-W cross gable over N portion and added pedimented dormer mass over bay/porch.
Rerun with arg 3; render3 (render3) viewed against photos. Metadata updated: iterations=3, independentReview recorded, renders include render3. Held: no.
