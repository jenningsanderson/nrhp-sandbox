---
nrhp_ref: '100005163'
name: Quinn's Garage
state: montana
county: Lewis and Clark
city: Augusta
address: 206 Main St.
gers_id: b40365db-31a6-4744-ae17-12da8232b6df
status: finished
publishable: true
held_reason: null
lon: -112.39237453999999
lat: 47.49263952
eave_height_m: 5.32
total_height_m: 5.32
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005163
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.39237453999999
  lat: 47.49263952
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000fd21ecca1d195cc0a3433b0213bf47409667148120195cc0a613645f0dbf474069caa9f81a195cc00800338408bf47409ae4ec4218195cc005300a270ebf4740fd21ecca1d195cc0a3433b0213bf4740
  bbox:
  - -112.3926089
  - 47.4924474
  - -112.3921058
  - 47.4927676
  index_anchor_offset_m: 3.77
---

# 100005163 Quinn's Garage — sculpting candidate (rebuild from scratch)

206 Main St., Augusta. Candidate only; models-by-gers/index untouched.
NPS NOT DIGITIZED: Text and Photos PDFs are 'Unknown Asset' placeholders (listed 2020).

## Evidence (index.yaml + old docstring; Historic Montana + 2019 facade photos)
- "seventy-five-by-one-hundred-foot garage"; "cast concrete block";
  "oversized wooden swinging doors on the west elevation"; tall interior roof trusses.
- Photos (Pete Brown, June 2019, per docstring): 1-story light-gray concrete block,
  flat parapet roof, west facade large paired wooden doors at north end, 2 small grid
  windows, orange pedestrian door, 4 large plate-glass windows with one boarded panel
  between, boarded windows on north long side.

## Materials
Light-gray cast concrete block (ashlar texture), grey flat roof, cream trim,
dark glass/door accent. Orange pedestrian door modeled dark (4-material limit).

## Anchor / footprint
GERS b40365db-31a6-4744-ae17-12da8232b6df, anchor (-112.3923745, 47.4926395) verified.
ML diamond 22.73x30.23 m matches documented 75x100 ft (22.86x30.48 m). Local frame
x=depth toward ESE (-32.9 deg) x[-12.16,18.18], y=along west facade y[-13.65,9.11];
west short edge is principal facade. Height 5.32 m retained (Overture, photo agrees).

## Stages / improvements
1. Massing: block box, flat parapet roof + cap.
2. Openings: swinging doors, plate glass + boarded panel, pedestrian door, boarded
   north windows, inferred south/east windows.
3. Refinement: block coursing bands, blank sign panel, door stiles, facade pilasters.

## Gaps
Sign lettering omitted (blank panel); south/rear elevations inferred; roof form behind
parapet undocumented (flat slab; tall trusses are interior); small grid windows merged
into plate-glass rhythm.

## Judge reviews

# JUDGE - 100005163 Quinn's Garage (tranche C)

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
Footprint 4.5 | Massing 3.5 | Openings 4 | Detail 3.5 | Mean 3.875
75x100ft block, flat parapet, W swinging doors + plate glass + pedestrian door read in z-buffer; long sides sparse/boarded.

## Sculptor-claim check (after blind scoring)
NPS not-digitized label correct; Historic Montana 75x100ft/cast block/W doors corroborated. Sign lettering omitted, S/E inferred - flagged.

## Stage-4 largest fix
No geometry fix; z-buffer verification render.

## Final verdict
Final scores F/M/O/D: 4.5 / 3.5 / 4 / 3.5 = 3.875
**PASS**
