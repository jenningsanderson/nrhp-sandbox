---
nrhp_ref: '94000042'
name: Casper Motor Company--Natrona Motor Company
state: wyoming
county: Natrona
city: Casper
address: 230 W. Yellowstone Hwy.
gers_id: 160ff10e-879b-48b9-8ace-bbd759a84b99
status: held
footprint_problem: too-big
lon: -106.3277873
lat: 42.848635
eave_height_m: 7.0
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000042
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; merged 2475m2 outline vs documented ~1059m2 block+wash bay
    modelled inside, neighbour excluded, anchor unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3277873
  lat: 42.848635
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000b4d8dc87f2945ac06e0e7cb19c6c4540f9a6446df6945ac0159ee117a86c4540a3efc91efc945ac0a6f4a7e8a36c4540d22e4be0fb945ac0e8cfc831a36c4540b81ff0c000955ac0de19129c9f6c454079b29b19fd945ac0f5ae8bec946c4540b4d8dc87f2945ac06e0e7cb19c6c4540
  bbox:
  - -106.328171
  - 42.8482948
  - -106.3273029
  - 42.8488798
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; merged 2475m2 outline vs documented ~1059m2 block+wash bay
  modelled inside, neighbour excluded, anchor unverified
---

# 94000042 - Casper Motor Company--Natrona Motor Company

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view (south front)) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos in shared Wyoming NPS cache 2026-12-30 (already cached; no new NPS fetch); Section 7 continuation read, exterior photos viewed. 1918 Mission/Spanish Colonial Revival auto showroom/garage, documented 100x114 ft (30.5x34.7 m), two-story brick, concrete foundation/full basement exposed north, flat built-up roof with covered central skylight, NE flat-roofed wash bay. South five segments between prominent brick columns through projecting cornice with white terra-cotta caps (larger end columns, geometric terra-cotta, triangular caps); two wooden overhead garage doors, other segments glass display + 12-light clerestories, central segment two entrances/boarded transoms, third east entrance, brick kickplates, concrete water table, white-painted facade, boxed red-clay-tile cornice, recessed signboard. East/west stepped parapets with five pairs of 20-light metal-sash windows; north rear windows, exposed basement overhead door, loading dock/door, blocked bays; west partly covered by adjacent retail. Photos viewed: south front, north rear+east, west, north rear+west, interiors (1993).

## Match decision / footprintProblem evidence

Top candidate Overture-named for this building (name-sim 1.00, 8.2 m) but merged: 58.8 m south frontage x 43 m deep, 2475 m2 vs documented 1059 m2, containing documented block at east end + smaller SW paint store/retail + NE wash-bay depth. Documented 30.5x34.7 m block + NE wash bay modelled inside it; neighbour not modelled. footprintProblem: too-big (single value). Anchor merged-ring vertex-mean, unverified.

## Stages

1 Massing: documented block, NE wash bay, flat roof/skylight, stepped side parapets. 2 Openings: south display/clerestory/garage/entrances, east/west tall window pairs, north rear/basement/loading/blocked bays, chimney. 3 Materials: brick columns + terra-cotta caps, red-tile cornice, signboard (unlettered), water table, kickplates, foundation. Render viewed vs south-front photo: five-segment rhythm, columns and tile cornice read correctly; flat grey roof corrected from tile in iteration.

## Palette / heights

White-painted brick, dark-red brick columns/tile cornice, grey flat roof, pale overhead doors. Heights photo-estimated: parapet 7.0 m, caps 8.1 m.

## Gaps / unmodelled complex members

Terra-cotta geometric pattern, bracket recesses, sign lettering and interior trusses/showroom not modelled; basement slope approximated at grade; merged neighbour excluded. No Mapillary needed.

## Judge reviews

# Judge review — 94000042 Casper Motor Company--Natrona Motor Company

Independent judge: a separate agent who did not sculpt this model, judging
very critically against nomination Section 7 + photos and `render.png`
(sculpt.py inspected for hidden elevations/material factors).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing a fix round,
not withheld.

Candidate verification: `candidate.gltf` == `rounds/stage-3.gltf`,
sha256 `946989e672da8fec1efe499a340207abd4288329ad5b34382d891e00fce08e4f`
(both files).

## Evidence viewed

Cached NPS files only (no new NPS fetch, no Overpass): Section 7 text
(`94000042.txt`, continuation pp. 10-12) and photo sheet
(`94000042-sheet.jpg`: south front, north rear+east, west, north rear+west,
interiors, 1993). Section 7: 1918 Mission/Spanish Colonial Revival
showroom/garage, 100 ft E-W x 114 ft N-S (30.5 x 34.7 m), two-story brick,
concrete foundation/full basement exposed on the sloping north side, flat
built-up roof with covered central skylight, flat-roofed NE wash bay.
South facade: five segments between prominent brick columns extending
through the projecting cornice, white terra-cotta caps, larger end columns
with geometric terra-cotta and triangular caps, twin bracket recesses on
inner columns; two wooden overhead garage doors, remaining segments glass
display windows with two sets of 12-light clerestories, central segment
largest with two entrances/boarded transoms, third east entrance, brick
kickplates, projecting concrete water table; facade painted white except
kickplates and column portions above the cornice; boxed projecting cornice
with red clay tile roof; recessed signboard band. East/west: stepped
parapets, five pairs of 20-light metal-sash windows (NE last step shorter,
one window); north: rear windows, exposed basement overhead door, loading
dock/door, blocked bays; west partly covered by adjacent retail.

## Identity / footprint check

Identity is confident (Overture-named for this building, name-sim 1.00 per
README; address/form agree with Section 7), but the footprint is not the
documented building alone: README records a merged 58.8 m frontage x 43 m,
2,475 m2 polygon vs the documented ~1,059 m2 block, also containing the
smaller SW paint store/retail neighbour. The model correctly builds the
documented 30.5 x 34.7 m block (+ NE wash bay) inside it and omits the
neighbour, so on the map it will not fill/root in its matched footprint
and the merged-ring anchor is unverified.

footprintProblem: too-big

(The sculptor wrote the invalid value `merged-footprint`; it is mapped
here to the allowed value `too-big` because the matched polygon is more
than twice the documented area and contains a second building. This
JUDGE.md is the only file touched; README/index still carry the invalid
value for the coordinator to fix.)

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 2.0 |
| Footprint | 2.0 |
| **Mean** | **2.40** |

Verdict: HELD

Pass-bar assessment: fails every leg — mean 2.40 < 3.5, four categories
< 3, footprint 2.0 < 3. HELD = below bar, needs a fix round, not withheld
(ship-everything).

Scoring notes: massing has the right documented plan, flat roof/skylight
and stepped side parapets, but reads squat/one-story in the render, the
NE wash bay (12.8 x 7.7 m in code) is oversized relative to the photos,
and the exposed north basement/slope is absent. Openings: south rhythm is
present in code but the central display window overlaps both central
entrances and the east display overlaps the third entrance, so the
entrances barely read; east/west "five pairs" are single 2.6 m windows,
not pairs, and no 12-/20-light subdivision reads. Features: caps are flat
slabs, not triangular terra-cotta caps; end columns are barely larger;
no geometric terra-cotta, bracket recesses or legible signboard (signboard
trim is the same tone as the wall). Materials is the worst category after
footprint (see below).

## Largest remaining discrepancy

The south facade's material logic is inverted against Section 7 and the
front photo. The nomination is explicit that the brick facade is painted
white *except* the kickplates and the column portions above the cornice;
the model instead runs full-height dark-red columns (accent material,
0 to TOTAL-0.25 in code) against taupe-grey walls, under a thick dark
cornice band, with the display segments as near-black slabs and the
overhead doors as blank pale slabs. In `render.png` it reads as a dark
colonnade over boarded bays, not the white-painted five-segment showroom
front with glass display, clerestories and signboards in the photo.

## Specific fixes

1. Repaint the facade per Section 7: white walls *and* white column
   shafts below the cornice; dark-red brick only above the cornice and at
   kickplates; red clay tile confined to the boxed cornice slope, thinner
   and projecting, not a full-width dark beam.
2. Make the five south segments legible and non-overlapping: shrink/move
   the central display so both central entrances with boarded transoms
   read, separate the east entrance from the east display, give overhead
   doors panel divisions, display glass a glass tone, and clerestories a
   visible 12-light grid; make the recessed signboard band contrast with
   the wall.
3. End columns distinctly larger with triangular white terra-cotta caps
   (prisms, not slabs) and a geometric terra-cotta panel; add twin bracket
   recesses below the secondary cornice on the four inner columns.
4. East/west windows as five *pairs* of tall 20-light metal-sash units
   under each parapet step (single unit at the short NE step), with light
   division; verify stepped-parapet step heights/direction against the
   rear+east and rear+west photos in a NE/NW render.
5. Reduce/verify the NE wash bay against the photos, model the exposed
   north basement level (overhead door, loading dock, blocked bays) with
   the northward slope instead of burying it at grade, and re-render from
   the south-front and north-rear photo viewpoints.
6. Footprint: seek a split/corrected footprint in latest Overture or
   document the documented block's verified position inside the merged
   polygon; do not stretch the building to fill it. Replace the invalid
   `merged-footprint` value with `too-big` in README/index/extras.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix): cached Wyoming NPS Section 7
text + photo sheet (south front, north rear+east/west, west, interiors)
re-viewed, stage-5 `render.png` and `sculpt.py` build5 inspected; no
Overpass, no new NPS fetch. Candidate verified:
`candidate.gltf` == `rounds/stage-5.gltf`, sha256
`17c854197c58c8da73250bd65499aa89341704d0f7f62ed0b76b72a6d1cbfed8`.

Identity: confident — Overture-named (name-sim 1.00), 230 W. Yellowstone
Hwy., form/address agree with Section 7. The matched polygon remains
merged (58.8 x 43 m, 2,475 m2 vs documented 30.5 x 34.7 m / ~1,059 m2
block plus SW neighbour); stage 5 correctly does not stretch the
documented block to fill it, but the merged-ring anchor is unverified
and the model will not root in/fill its matched footprint. Appearance
does not cure a merged footprint.

footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 4.0 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.0 |
| **Mean** | **3.30** |

Verdict: HELD

Pass-bar assessment (mean >= 3.5, no category < 3, footprint >= 3):
fails mean (3.30) and footprint (2.0). HELD = below bar, needs a
further round, not withheld (ship-everything); a provisional/merged
footprint is not passed on appearance. Notes: white facade/column
shafts, dark brick only above cornice/kickplates, thinner red-tile
cornice, contrasting signboard, non-overlapping entrances/display,
panelled overhead doors, 12-light clerestory grids, larger end columns
with triangular caps/diamond panels, paired side windows, reduced NE
wash bay and modelled north basement all read or are present in code.
Deductions: walls render grey-white, flat-roof field is pale tan trim
(not grey built-up) with an oversized dark-red covered-skylight slab,
overhead doors read dark-brown rather than pale wood, signboard/
terra-cotta/bracket detail is unlettered/minimal, stepped parapets and
north basement/slope barely read in the render, and the block still
reads squat against the tall rear elevations in the photos.

## Largest remaining discrepancy

The merged too-big footprint itself: the documented showroom is modelled
inside a polygon more than twice its area containing a second building,
with an unverified merged-ring anchor — on the map it cannot root
correctly, however much the south facade has improved. Within the model,
the pale roof field plus dark skylight slab is the largest visual error.

Regression vs stage 3 (2.40 HELD: 3.0/2.5/2.5/2.0/2.0): no regression;
massing +0.5, openings +1.5, features +1.0, materials +1.5, footprint
unchanged at 2.0; mean 2.40 -> 3.30, still HELD.
