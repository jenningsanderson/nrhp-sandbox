---
nrhp_ref: '80004271'
name: Evans, Christmas Gift, House
state: montana
county: Lewis and Clark
city: Helena
address: 404 N. Benton Ave.
gers_id: a0b57902-2ef9-4687-a2ae-ddc6125c5e8b
status: finished
publishable: true
held_reason: null
lon: -112.04154597647059
lat: 46.590658805882356
eave_height_m: 4.71
total_height_m: 8.38
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004271
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04154597647059
  lat: 46.590658805882356
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000001100000003475dc6a8025cc0150b32b89c4b474085a97702ab025cc0f7f186ea9c4b474085d78926ab025cc0b1378cdd994b47404a4cab7caa025cc03abf72ce994b474091291f82aa025cc070bec74f994b474014538e6ea9025cc0940a7437994b47409e7e5017a9025cc08ea960f9984b4740b67b03dda8025cc0f3e49a02994b474009d91e62a8025cc02ffd4b52994b4740a4b789a4a7025cc0c3bc2253994b47406f17f5a4a7025cc0a5d189a9994b474022aef776a6025cc0cf5037ab994b474081cd3978a6025cc0b045c1429c4b47403904334ba7025cc01b86ea419c4b47403904334ba7025cc021e7fd7f9c4b47408c721f6fa8025cc08c27277f9c4b474003475dc6a8025cc0150b32b89c4b4740
  bbox:
  - -112.0416962
  - 46.5906059
  - -112.0414102
  - 46.5907262
  index_anchor_offset_m: 1.27
---

# 80004271 Evans, Christmas Gift, House — sculpting candidate (rebuild from scratch)

404 N. Benton Ave., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story bell-cast mansard roofed residence, French second empire style combined
  with high Victorian detailing"; rectangular plan, bays north and south.
- Full porch replaced by "pedimented portico that covers only the front entrance".
- Front "two 1-over-1 double-hung sash windows capped by round arches with keystones,
  left of main entrance, typical of all windows on the brick walled lower portion".
- "dormered bell-cast mansard roof, paired brackets and panels below eaves, dormers
  recessed at center of mansard slope... topped with cast-iron cresting".
- South one-story half-octagonal bay, single dormer vs two front dormers; north
  two-story bay with dormer above; rear kitchen/breakfast wing, single rear dormer.
- Restoration colours: "light olive green exterior walls, blue panels on trim band,
  yellow-gold highlighting trim" — approximated olive wall / cream trim / dark cresting
  (writer has one trim material; blue/gold not separable, flagged).

## Materials
Olive-painted brick texture, dark mansard, cream trim, dark glass/cresting accent.

## Anchor / footprint
GERS a0b57902-2ef9-4687-a2ae-ddc6125c5e8b, anchor (-112.041546, 46.5906588) verified.
Frame -3.7 deg; footprint local x[-11.29,10.59] y[-5.96,6.75]. Main block east,
rear wing west, south bay at angled footprint protrusion; portico built proud east
of footprint front line. Heights: brick eave 4.71 (Overture), mansard cap 8.05,
cresting 8.38 (photo ratio).

## Stages / improvements
1. Massing: main + wing bell mansards, south bay, north bay.
2. Openings: arched keystone windows, portico+pediment, dormers 2E/1S-bay/1W/1N/1S.
3. Refinement: bracket band + paired brackets, perimeter cresting, bay panel band, chimney.

## Gaps
South bay half-octagon approximated rectangular; bay cap merges into main mansard;
dormer cheeks/pediments simplified; NW 1930s stair enclosure not separately modeled;
rear wing fenestration inferred.

## Judge reviews

# JUDGE - 80004271 Evans, Christmas Gift, House (tranche C)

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
Footprint 4 | Massing 4 | Openings 4 | Detail 4 | Mean 4.000
Bell-cast mansard, recessed dormers, cresting, arched keystone windows, portico, S bay, rear wing all read.

## Sculptor-claim check (after blind scoring)
Claims align; S bay rectangular vs half-octagon and blue/gold trim not separable - flagged, minor.

## Stage-4 largest fix
No geometry fix; z-buffer verification render.

## Final verdict
Final scores F/M/O/D: 4 / 4 / 4 / 4 = 4.00
**PASS**
