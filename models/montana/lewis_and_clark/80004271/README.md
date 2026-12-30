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
painter-sorted iteration 3 occludes windows/storefronts that exist in geometry):
Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >=3, no category <3, mean >=3.5.
No overwrite: models-by-gers/ and county index.yaml untouched; sculpt.py and
candidate.gltf untouched. Judge additions only: JUDGE.md, iteration 4 (judge),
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
