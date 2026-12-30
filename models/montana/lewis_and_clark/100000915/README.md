---
nrhp_ref: '100000915'
name: Dorsey Grocery and Residence
state: montana
county: Lewis and Clark
city: Helena
address: 401 N. Hoback St.
gers_id: 923f7d11-38ad-4454-9543-973d681a7a55
status: finished
publishable: true
held_reason: null
lon: -112.02546099999999
lat: 46.5879568
eave_height_m: 5.25
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000915
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.02546099999999
  lat: 46.5879568
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000002bf9d85da0015cc095456117454b474000fe2955a2015cc095456117454b474000fe2955a2015cc0166bb8c83d4b47402bf9d85da0015cc0166bb8c83d4b47402bf9d85da0015cc095456117454b4740
  bbox:
  - -112.025533
  - 46.587823
  - -112.025413
  - 46.588046
  index_anchor_offset_m: 2.63
---

# 100000915 Dorsey Grocery and Residence — sculpting candidate (rebuild from scratch)

401 N. Hoback St., Helena. Candidate only; models-by-gers/index untouched.
TEXT-ONLY: Photos PDF is the 1,965-byte NPS 'Unknown Asset' placeholder; no photo
viewpoint exists. Colours/heights/split are labeled inference.

## Evidence (index.yaml + old docstring)
- "one-story grocery component faces south onto 8th Avenue"; "two-story residence
  attached to its rear (north wall) faces west onto North Hoback Street".
- Grocery front-gable, false-front corners sawn off by 1975 leaving triangular gable;
  central recessed entry flanked by display windows, "eight fixed lights beneath
  four-light full-width transoms" (grid simplified).
- "Faux-brick plastic panels (red, running bond) veneer the bottom quarters of the west
  and south walls" (modeled as dark band, all grocery walls — simplification flagged).
- Residence cross-gabled, integral west porch + enclosed north porch, shed roofs,
  square post/brackets, faux-brick knee wall, exposed rafter ends, two interior brick
  chimneys, 1/1 windows with shutters. Aluminum siding over wood; asphalt shingles.
- Detached carriage-house/garage at north lot line omitted (not in GERS footprint).

## Materials
Light aluminium-siding clapboard texture, dark asphalt roof, dark glass/door accent,
cream trim. Faux-brick band uses accent (4-material writer limit).

## Anchor / footprint
GERS 923f7d11-38ad-4454-9543-973d681a7a55, anchor (-112.025461, 46.5879568) verified.
Axis-aligned footprint 9.18x24.65 m, x[-5.51,3.67] y[-14.79,9.86] used as-is;
grocery/residence split at y=-3.5 is interpretation. West porch built proud of footprint
(integral porch per text; footprint rectangle does not notch for it).

## Stages / improvements
1. Massing: grocery + residence blocks, front/cross gables.
2. Openings: storefront, porches, residence fenestration.
3. Refinement: faux-brick band, both chimneys, shutters, rafter ends, entry step.

## Gaps
Recessed entry modeled flush; display-window light count simplified; heights inferred
(grocery eave 4.3/ridge 6.9, residence 5.7/8.6; ML 5.25 blended rejected);
cross-gable topology simplified; colours inferred (text-only).

## Judge reviews

# JUDGE - 100000915 Dorsey Grocery and Residence (tranche C)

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
Footprint 3.5 | Massing 4 | Openings 4 | Detail 3.5 | Mean 3.750
1-story front-gable grocery + 2-story cross-gable residence; storefront display+entry visible in z-buffer (painter render occluded it); west/north porches, 2 chimneys.

## Sculptor-claim check (after blind scoring)
Text-only label correct (Photos PDF placeholder). Split/porch-proud interpretation flagged. Faux-brick band all walls vs W/S text - minor.

## Stage-4 largest fix
No geometry fix; z-buffer verification render.

## Final verdict
Final scores F/M/O/D: 3.5 / 4 / 4 / 3.5 = 3.75
**PASS**
