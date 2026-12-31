---
nrhp_ref: '93001011'
name: Pioneer School
state: wyoming
county: Park
city: Clark
address: Co. Rd. 1-AG N of Badger Basin
gers_id: 9e067a22-83e1-4441-b194-be3758316d73
status: finished
footprint_problem: too-small
lon: -109.08414318333332
lat: 44.97295596666667
eave_height_m: 4.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001011
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.08414318333332
  lat: 44.97295596666667
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000ecb5ea8461455bc0b92b05ee8a7c46407490211164455bc0cb68e4f38a7c464032cfa51364455bc0ccb6d3d6887c46402d5dc13662455bc0e4f8a1d2887c4640989dea3562455bc08a09c5b1897c46404bd52c8661455bc0608a17b0897c4640ecb5ea8461455bc0b92b05ee8a7c4640
  bbox:
  - -109.0842332
  - 44.9729255
  - -109.0840771
  - 44.9729905
publishable: true
held_reason: null
gers_ids:
- 9e067a22-83e1-4441-b194-be3758316d73
- 5cdbec70-b6dd-4a31-93f3-7776f425de84
---

# 93001011 - Pioneer School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-5.gltf`; candidate = stage 5,
hash-verified; `rounds/stage-1..3.gltf` unchanged). Rendered with
`pipeline/manual/render_fit.py` (`render.png` SE view, `render-north.png`
north/rear view) and visually compared with the nomination photos. Wall
texture itself carries the white clapboard colour (white
baseColorFactor). No generic generator, no photo textures, no Mapillary,
no Overpass. Index/county README/JUDGE are the coordinator's; not touched.
Status: **PENDING-REJUDGE** after stage-5 fix (judge HELD stage 3, mean
3.40), publishable false. Nomination Text+Photos
fetched cache-first sequentially from NPS pdfhost (200s, no 429) to the
shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

1914 Curtis Oehme; large rectangular 1.5-story wood-frame school on
concrete daylight basement, faces south, medium hipped roof over one-room
classroom + 1956 music-room addition north, gabled 1953 east teacherage,
entrance/bell tower between classroom and teacherage facing south, white
with dark green trim (originally brick red), lap siding, wood shingles
(asphalt rear), 1956 bank of three double windows south classroom wall,
two west windows covered. Photos: pedimented entry, PIONEER SCHOOL sign,
louvered bell cupola/pyramidal cap/finial, tall south windows, lower
teacherage, long low north addition, brick chimney, entry stairs.

## Match decision / footprintProblem evidence

Candidates `9e067a22-83e1-4441-b194-be3758316d73` (78 m2, 15.5 m, SE
notch) and `5cdbec70-b6dd-4a31-93f3-7776f425de84` (15 m2 east fragment)
are ML splits of one long E-W building (combined ~18x7 m); both listed in
FOOTPRINTS, primary GERS is the larger. North music room lies outside
both polygons. footprintProblem: too-small (single value). Anchor primary
ring vertex-mean, unverified; never the NRHP point.

## Stages

1. Massing: classroom hip block, entry/bell tower + cupola, teacherage
   gable east, music-room hip north, chimney.
2. Openings/features: south three-double bank, west windows, entry door/
   steps/sign, cupola louvers, teacherage/music/basement windows.
3. Materials/refinement: concrete basement bands, cornice bands, corner
   boards, finial, stair railings.

## Stage 5 fix (judge HELD 3.40)

Teacherage bulk down: eave 3.4 to 2.85 m, ridge 5.3 to 4.3 m, depth
6.2 to 4.8 m, south face set back to y=-2.0 behind the classroom front
(y=-3.4) and entry (y=-3.9), so classroom + bell tower dominate.
White clapboard palette raised to near-white (texture carries the
colour, white factor) with dark-green accent eave bands and corner
boards and a lightened shingle roof, keeping the concrete basement
band distinct. Pedimented entry porch modelled: deck, columns, gable
pediment and lettered PIONEER SCHOOL sign board (dark-green glyph
blocks on a pale board). The two west classroom windows are now
covered/boarded white panels with boarding strips as documented, not
open glazing. North/rear render added (`render-north.png`) showing the
music-room addition; its exact depth remains interpretive (outside
both ML fragments, source: rear-photo proportion, not surveyed).
footprintProblem remains `too-small`, anchor unverified.

## Palette / heights

White clapboard (near-white), lightened shingle roofs, dark green
glazing/trim. Classroom eave 4.8 m ridge 7.1 m, teacherage eave 2.85 m
ridge 4.3 m, cupola finial 9.6 m — photo-estimated; Overture 3.31 m is
the ML fragment height only.

## Gaps

Sign lettering as glyph blocks, not true letterforms; interior cloak
room/furnace, playground and propane tank not modelled; north addition
exact depth interpretive.

## Judge reviews

# JUDGE — 93001011 Pioneer School

Independent judge (did not sculpt this model), stage 3. Very critical pass
against the nomination evidence summarised in README.md/sculpt.py
(Section 7 + 1992 photos: front, front+side, side+rear, rear, entrance
detail, playground), render.png (SE view) and sculpt.py geometry.
No sculpt.py/README edits; this JUDGE.md is the only file touched.
No Overpass used.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule applies: HELD means below the bar / iterate another
round, not withheld.
Candidate verified identical to stage 3: candidate.gltf md5
`0ee2d0a9d405f4f008c05402c2173bc5` == rounds/stage-3.gltf.

## Evidence

1914 Curtis Oehme; large rectangular 1.5-story wood-frame school on a
concrete daylight basement, faces south, medium hipped roof over the
one-room classroom plus 1956 music-room addition on the north, gabled
1953 east teacherage, entrance/bell tower between classroom and
teacherage facing south, white with dark green trim (originally brick
red), lap siding, wood shingles (asphalt rear), 1956 bank of three
double windows on the south classroom wall, two west windows covered.
Photos: pedimented entry, PIONEER SCHOOL sign, louvered bell
cupola/pyramidal cap/finial, tall south windows, lower teacherage, long
low north addition, brick chimney, entry stairs.

## Identity

Supported, anchor unverified. Primary GERS
`9e067a22-83e1-4441-b194-be3758316d73` (78 m2, SE notch) and east
fragment `5cdbec70-b6dd-4a31-93f3-7776f425de84` (15 m2) are ML splits
of one long E-W building (combined ~18x7 m); both are recorded in
FOOTPRINTS with the larger as primary. The classroom/entry/teacherage
sequence along that axis matches the nomination. Anchor is the primary
ring vertex-mean, unverified, never the NRHP point.

## footprintProblem

`too-small` (single value, as declared). The two ML fragments omit the
north music room, which the model correctly builds outside both
polygons; model bbox 18.75 x 12.45 m, 9.6 m high (finial), so depth
exceeds the fragments by design. E-W extent matches the combined
fragments; the music room's exact depth is interpretive, which caps
footprint fit despite the polygon, not the model, being at fault.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 3.0 | 3.40 | **HELD** |

- Massing/roof 3.5: hipped classroom, central entry/bell tower, lower
  gabled teacherage and north music-room hip are all present with
  plausible heights, but the teacherage is nearly the classroom's size
  in the render, flattening the documented hierarchy, and the north
  addition cannot be checked from the SE render.
- Openings/bays 3.5: south bank of three tall double windows,
  teacherage south/east windows, basement windows and cupola openings
  match the evidence; the two west windows are modelled open although
  Section 7 says they are covered, and the sign board is blank.
- Features 3.5: louvered cupola with pyramidal cap and finial, entry
  door/steps/railings, sign board and brick chimney all read; the
  pedimented entry porch is only a blank gable triangle above the door.
- Materials/color 3.5: white clapboard, dark shingle roofs and dark
  green glazing/trim are the documented palette in sculpt.py; walls
  render mid-grey/taupe rather than white, so the white-with-green-trim
  identity does not actually read in render.png.
- Footprint fit 3.0: correct E-W alignment on the combined fragments
  and a correctly declared too-small problem; docked for the
  interpretive northward extension and unverified anchor.

## Largest remaining discrepancy

Hierarchy and identity details: the teacherage rivals the classroom in
bulk, the walls read grey instead of white, and the two most
identifying front features — the pedimented entry and the PIONEER
SCHOOL sign — are a blank triangle and a blank board. It reads as a
generic schoolhouse, close to but not yet specifically Pioneer School,
which leaves the mean just below the 3.5 bar.

## Fixes for next round

1. Reduce/lower the teacherage relative to the classroom per photos so
   the classroom + bell tower dominate the south front; verify music-
   room depth against the rear photo and state the source.
2. Make walls read white with dark green trim in the render (check
   texture/baseColor interaction), keeping the concrete basement band
   distinct.
3. Model the pedimented entry porch as a pediment and give the sign
   board lettering or at least a legible sign panel proportion.
4. Cover/board the two west classroom windows as documented instead of
   modelling them as open glazing.
5. Add a north/rear render so the music-room addition and rear
   elevations can be judged, not only inferred from code.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix); only this section appended.
Completeness verified honestly: `candidate.gltf` == `rounds/stage-5.gltf`
(md5 `c22cbde5b382d4ef611c73b19540881f`, differs from stage 3),
README has a Stage 5 fix section and pending-rejudge status, and
`render.png` (SE) + `render-north.png` (north/rear) are present and viewed.
Evidence: 1914 1.5-story wood-frame school on concrete daylight basement,
hipped classroom, south entry/bell tower with louvered cupola, lower
gabled east teacherage, north music-room addition, white with dark-green
trim, south three-double window bank, two west windows covered,
pedimented entry with PIONEER SCHOOL sign.
Identity supported: primary GERS `9e067a22-83e1-4441-b194-be3758316d73`
plus east fragment are ML splits of one long E-W building; anchor primary
ring vertex-mean, unverified, never the NRHP point.
footprintProblem: `too-small` — fragments omit the north music room,
correctly built outside both polygons; its exact depth is interpretive
(rear-photo proportion, not surveyed), capping footprint fit.
Bar: mean >= 3.5, no category < 3, footprint fit >= 3; ship-everything
(HELD would ship, recorded honestly).

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 3.5 | 3.5 | 3.5 | 3.0 | 3.50 | **PASS** |

Teacherage is now visibly lower, shallower and set back so classroom +
bell tower dominate; pedimented entry porch (deck/columns/pediment/sign
board) is modelled, west windows are boarded panels in sculpt.py, walls
read light with dark-green trim/bands and distinct basement, and the
north render verifies the music-room addition. Regression check: no
regression vs stage 3 — hierarchy, entry, sign, covered windows and
rear verification all improved; sign glyph blocks are not legible
letterforms at render scale and walls still shade light grey rather
than true white, which caps features/materials at 3.5.

## Largest remaining discrepancy

The too-small footprint itself: the north music room extends beyond both
ML fragments with interpretive depth and the anchor is unverified, so
footprint fit stays at the 3.0 floor despite the model now passing.
