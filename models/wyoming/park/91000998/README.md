---
nrhp_ref: '91000998'
name: Blair, Quintin, House
state: wyoming
county: Park
city: Cody
address: 5588 Greybull Hwy.
gers_id: 0aa0c576-506a-43cf-8303-0d53fd8afe09
status: held
footprint_problem: too-big
lon: -109.001223475
lat: 44.50939116666667
eave_height_m: 3.1
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000998
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; provisional identity: extract-found polygon at published
    location, anchor unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.001223475
  lat: 44.50939116666667
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000d00000050487c3812405bc08aae0b3f38414640146faeab13405bc0a3f611ae364146408555061f14405bc07ff21c3636414640c06a1b3515405bc043a6214f3741464036c6f3be16405bc0674ef27e374146408f53742417405bc0043f051b32414640f563384316405bc034677dca3141464042a2bf8616405bc0a157f2672e414640148953f712405bc05a0751082e4146401bdc31d010405bc01d870b8a30414640f72d292d12405bc0c896e5eb32414640982b28b110405bc0df8ac4043541464050487c3812405bc08aae0b3f38414640
  bbox:
  - -109.0014125
  - 44.5092173
  - -109.0010188
  - 44.509529
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; provisional identity: extract-found polygon at published location,
  anchor unverified'
---

# 91000998 - Blair, Quintin, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-5.gltf`; candidate = stage 5,
hash-verified; `rounds/stage-1..3.gltf` unchanged). Rendered with
`pipeline/manual/render_fit.py` (`render.png` SE view, `render-ne.png`
NE view) and visually compared with the nomination photos. Wall texture
itself carries the sandstone colour (white baseColorFactor). No generic
generator, no photo textures, no Mapillary, no Overpass. Index/county
README/JUDGE are the coordinator's; not touched. Status:
**PENDING-REJUDGE** after stage-5 fix (judge HELD stage 3, mean 2.80),
publishable false. Nomination Text+Photos
fetched cache-first sequentially from NPS pdfhost (200s, no 429) to the
shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Frank Lloyd Wright 1952, only Wright work in Wyoming. Low linear house
on 4-ft grid; living room two superimposed ~24x32 ft rectangles at ~45°,
ashlar sandstone + full-height mullioned glass, mitred corners, large
square shed roof 25% slope high at NE wall, deep overhang, stone masses
through roof, stone piano bay in NE glass; flat roof to garage,
horizontal wood siding, thick soffits; south solarium enlarged
(kitchen/dining), patio with low stone planter; north covered walk from
carport to entry, very small angled north windows; double garage added.
Photos viewed: south across pond, east side, northeast side, living-room
interiors (1989).

## Match decision / footprintProblem evidence

Matches-file candidate `1c6b20d4-9c03-47cb-a038-599a54b6e87f` (score 0,
218 m from NRHP point) scrutinised and rejected: nothing in the Overture
extract within 218 m of the NRHP point is this house. Extract search
(`overture-wy-00039.json`) around the published exact location
44.509391,-109.001237 found OSM polygon
`0aa0c576-506a-43cf-8303-0d53fd8afe09` v1 whose ring vertex-mean is that
location, 33x35 m envelope with diagonal SE living-room edge, north wing
and west leg. Polygon area 771 m2 takes in garage/carport/terraces/roof
overhangs, so masses are modelled separately inside it, not filled.
footprintProblem: too-big (single value). Anchor ring vertex-mean,
unverified; never the NRHP point.

## Stages

1. Massing: diagonal living-room block + shed roof, north flat-roof wing,
   west garage leg, central + south solarium wings, stone chimneys.
2. Openings/features: full-height glass SE/NE/E living walls, piano bay,
   solarium glass + planter, small north windows, entry + covered walk,
   garage door, west windows.
3. Materials/refinement: stone corner piers, horizontal siding bands,
   soffit trim, clerestory strip, concrete slab edge.

## Stage 5 fix (judge HELD 2.80)

Roof lid split: shed roof shrunk/confined to the living room, steeper,
high at the NE glass (3.35 m SW to 5.75 m NE) with thick pale
fascia/soffit edge, no longer spilling over the wings; north, west
garage, central and solarium wings given visibly lower separate flat
roofs (2.85-3.12 m) with soffit bands and pale flat decks. Living
glass is now continuous full-height mullioned walls on the SE/NE/E/
NE-top edges (4-ft-grid mullions, horizontal rails, mitred corners,
only stone sill, two stone piers and the piano bay breaking it),
rising to 4.6 m (~15 ft) at NE, with clerestory glass on the NW wall.
Piano bay enlarged in stone with cap and slit window; entry, covered
walk (columns, walk roof/fascia/slab from carport), panelled garage
door and solarium planter/patio made legible in the SE and NE renders.
Ashlar sandstone (wall texture) differentiated from pale horizontal
wood siding (trim walls + dark siding bands) on the flat-roof wings.
footprintProblem remains `too-big`; identity/orientation of polygon
`0aa0c576` still provisional, anchor unverified.

## Palette / heights

Red/gold ashlar sandstone, pale horizontal wood siding, dark roofs
with pale flat decks/fascias, blue-green glass. Flat wing roofs
2.85-3.12 m, shed roof 3.35-5.75 m (NE glass ~15 ft), chimney 6.4 m —
Section 7/photo estimated.

## Gaps

Exact internal wing subdivision vs polygon is interpretive; mahogany
ceiling, built-ins and landscape/pond not modelled. Judge should check
identity/orientation of the extract-found polygon.

## Judge reviews

# JUDGE — 91000998 Blair, Quintin, House

Independent judge (did not sculpt this model), stage 3. Very critical pass
against the nomination evidence summarised in README.md/sculpt.py
(Section 7 + 1989 photos: south across pond, east, northeast, interiors),
render.png (SE view) and sculpt.py geometry. No sculpt.py/README edits;
this JUDGE.md is the only file touched. No Overpass used.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule applies: HELD means below the bar / iterate another
round, not withheld.
Candidate verified identical to stage 3: candidate.gltf md5
`522c5a0022f5e8eb0b50f9b35e216c05` == rounds/stage-3.gltf.

## Evidence

Frank Lloyd Wright 1952, only Wright work in Wyoming. Low linear house on
a 4-ft grid; living room of two superimposed ~24x32 ft rectangles at
~45 degrees, ashlar sandstone + full-height mullioned glass with mitred
corners, large square shed roof at 25% slope high at the NE wall with
deep overhang, stone masses through the roof, stone piano bay in the NE
glass; flat roof to the garage, horizontal wood siding, thick soffits;
enlarged south solarium (kitchen/dining) with patio and low stone
planter; north covered walk from carport to entry, very small angled
north windows; double garage added.

## Identity

PROVISIONAL but well argued. The matches-file candidate
`1c6b20d4-9c03-47cb-a038-599a54b6e87f` (score 0, 218 m from the NRHP
point) was scrutinised and rejected; the modelled OSM polygon
`0aa0c576-506a-43cf-8303-0d53fd8afe09` v1 sits at the published exact
location (ring vertex-mean 44.509391,-109.001237) with a diagonal SE
living-room edge, north wing and west leg matching the Wright plan.
Anchor is the ring vertex-mean, unverified, never the NRHP point.
Identity/orientation of this extract-found polygon still wants an
independent map/photo check before it is treated as confirmed.

## footprintProblem

`too-big` (single value, as declared). The 33x35 m / 771 m2 polygon
takes in garage/carport/terraces/roof overhangs; masses are modelled
separately inside it rather than filling it. Model bbox 30.5 x 32.6 m,
6.4 m high, sits inside the envelope, but the internal wing subdivision
is interpretive and the shed-roof quad spills over the flat-roof wings,
merging volumes the polygon keeps distinct.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 3.0 | 2.5 | 3.0 | 3.0 | 2.80 | **HELD** |

- Massing/roof 2.5: in render.png one giant dark, near-flat roof lid
  covers living room, north wing and west leg alike; the 25% shed slope,
  high NE wall and low linear Wright plan do not read, and the separate
  flat-roof wings are swallowed (the README notes an earlier shrink, but
  the roof still dominates every wall under it).
- Openings/bays 3.0: full-height glass bays on the SE/NE/E living walls,
  solarium glass and small north windows are present in code, but they
  render as discrete dark panels between wide stone piers, not the
  continuous mullioned glass with mitred corners that defines the house.
- Features 2.5: stone chimney masses, piano bay, patio planter, covered
  walk columns and garage door exist in sculpt.py yet are barely legible
  in the render — the piano bay is an undifferentiated brown mass at
  right, the covered walk/entry are hidden under the roof lid.
- Materials/color 3.0: red/gold sandstone, dark roof and blue-green
  glass are plausible; horizontal siding bands, soffit trim and
  clerestory strip do not read at render scale, walls are flat brown.
- Footprint fit 3.0: inside the too-big polygon with the diagonal edge
  echoed; docked for interpretive subdivision, the 29 m west leg, and
  roof geometry merging distinct wings.

## Largest remaining discrepancy

The roof. A single oversized dark plane makes a low, linear,
glass-walled Wright house read as a brown warehouse under a lid: shed
slope, high NE glass, flat-roof wing hierarchy, entry/covered walk and
garage leg are all lost beneath it, which is the opposite of the
nomination photos' horizontal, ground-hugging composition.

## Fixes for next round

1. Shrink and steepen the living-room shed roof to the documented
   square plan at 25% slope, high at the NE wall, and stop it spilling
   over the north/west flat-roof wings; give those wings visibly lower,
   separate flat roofs with thick soffits.
2. Make living-room glass continuous full-height mullioned walls with
   mitred corners and only the documented stone piers/masses breaking
   it; raise NE glass toward the documented ~15 ft under the high eave.
3. Make the piano bay, entry + covered walk, carport/garage leg and
   solarium planter legible in a render matching a nomination photo
   viewpoint (south across pond / northeast), not only in code.
4. Verify identity/orientation of polygon `0aa0c576` against imagery or
   the published location independently; record the check, keep anchor
   flagged unverified until then.
5. Differentiate ashlar sandstone from horizontal wood siding by tone/
   banding so the two documented wall systems read separately.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix); only this section appended.
Completeness verified honestly: `candidate.gltf` == `rounds/stage-5.gltf`
(md5 `28fcbff0896a54db9e1a16ef8c1fb40e`, differs from stage 3),
README has a Stage 5 fix section and pending-rejudge status, and
`render.png` (SE) + `render-ne.png` (NE) are present and viewed.
Evidence: Wright 1952 low linear house, diagonal living room with
full-height mullioned glass/mitred corners, square shed roof high at NE,
stone piano bay/masses, flat-roof wings with horizontal siding, south
solarium/planter, north covered walk/carport, double garage.
Identity PROVISIONAL: extract-found polygon
`0aa0c576-506a-43cf-8303-0d53fd8afe09` at the published exact location
with diagonal SE edge/north wing/west leg; matches-file candidate rejected;
anchor ring vertex-mean, unverified, never the NRHP point.
footprintProblem: `too-big` — 33x35 m / 771 m2 polygon includes
garage/carport/terraces/overhangs; masses modelled separately inside it,
internal subdivision interpretive.
Bar: mean >= 3.5, no category < 3, footprint fit >= 3; ship-everything
(HELD ships, recorded honestly).

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.0 | 3.0 | 3.20 | **HELD** |

The single roof lid is gone: the steeper shed roof is confined to the
living room, high at the NE glass, with visibly lower separate flat
decks over the wings; living glass is now continuous mullioned walls,
and the NE render shows the stone piano bay with slit window and the
covered-walk columns. Regression check: no regression vs stage 3 —
roof hierarchy, glass continuity and feature legibility all improved.
Still docked: pale flat decks are large/blank and compete with the shed
roof, stone reads flat brown with siding differentiation only faint,
entry/garage/solarium planter remain hard to pick out, and identity/
orientation of the polygon is still provisional/unverified.

## Largest remaining discrepancy

Material/feature legibility at render scale: ashlar sandstone vs
horizontal wood siding, entry, garage and planter still barely read, so
despite the corrected roof/glass it reads as generic flat-roofed glass
blocks rather than specifically Wright's Blair House.
