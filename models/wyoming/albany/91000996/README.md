---
nrhp_ref: '91000996'
name: William Goodale House
state: wyoming
county: Albany
city: Laramie
address: 214 S. Fourteenth St.
gers_id: 32bcaa72-bc7f-4fab-b110-7c88a2da2775
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
footprint_evidence: wyoming-matches.json top candidate 32bcaa72 unnamed, 13.7 m from
  NRHP point, 330.3 m2 (Overture 2026-12-16.0, OpenStreetMap), identity by 214 S.
  Fourteenth / Grand Ave corner position; but outline is a skewed 13.2x30.0 m strip
  running far north of the house (merged/oversize northward), so model is documented
  house + attached garage in southern ~2/3 of outline, north tip unmodelled. footprintProblem
  wrong-shape (single value)
lon: -105.58024882
lat: 41.31046757
eave_height_m: 5.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000996
sculpt: sculpt.py
anchor:
  lon: -105.58024882
  lat: 41.31046757
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json candidate 1)
  version: 1
  wkb: 010300000001000000090000001310937021655ac04712ceb8baa74440e301c00c21655ac037fe4465c3a744402fc4454923655ac054a1269fc3a744409a779ca223655ac0ed7e15e0bba744400c78996123655ac0db4136dabba74440be95366623655ac02fb65a71bba744408f9e6c1423655ac05f3af768bba74440a1db4b1a23655ac083fc6ce4baa744401310937021655ac04712ceb8baa74440
  bbox:
  - -105.5803
  - 41.3103858
  - -105.5801422
  - 41.3106574
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000996 - William Goodale House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `rounds/stage-1..3.gltf` retained untouched, `candidate.gltf` equals stage 5, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos from shared Wyoming NPS cache 2026-12-30 (already cached; no new NPS fetch, no 429); Section 7 continuation read, photo sheet viewed. 1931 Tudor Revival, large two-story blonde native sandstone, steep terra-cotta tile roof, prominent cross gables each elevation with red-brick half-timbering (stage 3 accent strips), east facade two cross-gable bays (south casement + opal round-arch window + triple casement; north massive sandstone chimney with two pots flanked by casements, opal arch below), centered stone entry porch with round-arch opening and batten door, south single gable with quadruple-casement bay under hipped terra-cotta roof, north intersecting gable + attached two-car garage, west back door and one-story shed extension. Stage 1 massing/cross gables/porch/garage/chimney, stage 2 Section 7 openings per elevation, stage 3 half-timbering/eave band/watertable/steps. Render SE view compared with nomination east-front and SE-corner photos; twin gables, chimney and porch read correctly, half-timbering is schematic strips.

## Footprint

wyoming-matches.json top candidate 32bcaa72 unnamed, 13.7 m from NRHP point, 330.3 m2 (Overture 2026-12-16.0, OpenStreetMap), identity by 214 S. Fourteenth / Grand Ave corner position; but outline is a skewed 13.2x30.0 m strip running far north of the house (merged/oversize northward), so model is documented house + attached garage in southern ~2/3 of outline, north tip unmodelled. footprintProblem wrong-shape (single value). Anchor is the footprint ring vertex-mean (sculpt origin), never the NRHP point; FOOTPRINTS/WKB embedded in `sculpt.py`.

## Stage 5 fix (HELD 2.80) — PENDING RE-JUDGE

Per JUDGE fixes: (1) east cross gables rebuilt as steep, enlarged
roofed projections (ridge 9.05 m) dominating the facade and breaking
the single main-slope read, with the massive sandstone chimney centred
in the north gable front plane, two pots, stone coursing; (2)
half-timbering redone in red-clay-brick tone (roof-mat) as geometric
patterning — verticals, horizontals and diagonal diamonds infilled with
sandstone — in east, south, north and west gables (west cross-gable
projections built), blonde sandstone (stone texture carries WALL
colour) separated from the terra-cotta tile roof; (3) stone entry porch
under the continuing main roof slope with three round-arch openings
(east/south/north, voussoir/keystone suggestion), batten door with
square opal window, adjacent opal arch windows now pale opal glass with
sidelights, muntins and keystones (not black); (4) garage under the
sloping north main gable with no separate gable roof, panelled two-car
door, south quadruple-casement bay divided into four casements under
its hipped terra-cotta roof, west shed extension checked; re-rendered
SE (`render.png`) and checked east-front and NW views against the
nomination photos. The unmodelled north tip of the wrong-shape GERS
outline remains unmodelled and is stated here; FOOTPRINTS/anchor
unchanged. `candidate.gltf` == `rounds/stage-5.gltf`; stages 1-3
retained untouched. Status: **PENDING RE-JUDGE**, publishable false.
JUDGE.md not edited.

## Judge reviews

# JUDGE — 91000996 William Goodale House (Albany County, WY)

Independent judge (did not sculpt), stage 3, 2026-12-30. Evidence:
nomination Section 7 text and Photos viewed from NPS cache
(`91000996-Text.pdf` / `91000996-Photos.pdf`, east front, north
side, west rear, SE corner views), `render.png`, README and
`sculpt.py` inspected for hidden elevations. No sculpt/README
edits; only this JUDGE.md written. Pass bar: mean >= 3.5, no
category < 3, footprint fit >= 3. Ship-everything: HELD = below
bar / iterate, not withheld.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`,
sha256 `30b5fdf76a6a6f735d871197e075b2221c2773000fe90b80d0332f49b98aa67a`.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.0 | 2.5 | 3.0 | 2.5 | 2.80 | **HELD** |

## Identity / footprintProblem

Identity by position, not name: candidate
`32bcaa72-bc7f-4fab-b110-7c88a2da2775` unnamed, 13.7 m from NRHP
point, 330.3 m2 (Overture 2026-12-16.0, OpenStreetMap), at the
214 S. Fourteenth St. / Grand Ave corner. footprintProblem:
`wrong-shape` — outline is a skewed 13.2x30.0 m strip running far
north of the house (merged/oversize northward). The model is the
documented house plus attached garage in the southern ~2/3 of the
outline with the north tip unmodelled, so on the map the model
does not fill its GERS outline and the garage reach north is
inferred, not outline-confirmed. Anchor ring-vertex-mean,
unverified.

## Evidence summary

Section 7: 1931 Tudor Revival, large two-story blonde native
sandstone (uncut rubble, irregular courses), steep terra-cotta
tile roof, prominent cross gables on each elevation with red clay
brick decorative half-timbering, boxed eaves. East facade: two
cross-gable bays (south double casement, opal round-arch window
with sidelights/voussoirs/keystone, triple casement; north massive
sandstone chimney with two pots flanked by casements, opal arch
below), centred stone entry porch under the main roof slope with
round-arch openings and batten door. South single gable with
quadruple-casement bay under hipped terra-cotta roof; north
intersecting gables with attached two-car garage under the sloping
main gable; west two cross gables, back door, one-story shed
extension. Render (SE) shows twin east gables, chimney and porch.

## Largest remaining discrepancy

The facade identity details are schematic in the wrong material:
half-timbering renders as black stick crosses on the gables, not
red clay brick geometric patterning infilled with sandstone; the
entry porch is a red shed slab over a single dark arch, not a
stone porch under the main roof slope with three round-arch
openings; and one huge main roof slope dominates the render while
the east cross-gable roofs barely separate, with the chimney
rising behind the north gable rather than centred in its front
plane as in the photos. Opal arch windows render black, and the
garage has its own gable roof instead of the main gable sloping
down over it.

## Specific fixes (next round, in order)

1. Rebuild east cross gables as steep, roofed projections dominating
   the facade, chimney centred in the north gable front plane with
   two pots; break up the single main-slope read.
2. Half-timbering in red-brick tone as geometric patterning in each
   gable (east, south, north, west), not black sticks; sandstone
   rubble tone/coursing separated from terra-cotta tile roof.
3. Stone entry porch under the continuing main roof slope: three
   round-arch openings with voussoir/keystone suggestion, batten
   door and adjacent opal arch window; opal glass pale, not black.
4. Garage under the sloping north main gable (no separate gable),
   south quadruple-casement bay and west shed extension checked
   against photos; re-render east front and SE corner viewpoints,
   and state the unmodelled north outline tip in the record.

## Re-judge stage5 (independent, 2026-12-31)

Candidate identity verified first: `candidate.gltf` == `rounds/stage-5.gltf`,
sha256 `cdfb9601a86838edf56f9a1fdb7898995df4552f18890f8345ee9a23e6cb1543`
(stage-3 hash in the original judge above is superseded). Evidence:
stage-3 JUDGE/README nomination Section 7 + photo summary, stage-5
README fix record, `render.png` (SE) viewed, and `sculpt.py`/glTF audit
(bbox 13.29 x 10.2 x 20.21 m, essentially stage-3 extent; east cross
gables to 9.05 m ridge, chimney in north-gable front plane). No new
NPS fetch; no Overpass. Only this JUDGE.md appended.

Identity by position, not name: GERS
`32bcaa72-bc7f-4fab-b110-7c88a2da2775` unnamed, 13.7 m from NRHP
point, 330.3 m2, at 214 S. Fourteenth St. / Grand Ave corner.
footprintProblem: `wrong-shape` (single value) — skewed 13.2x30.0 m
strip running far north of the house; model is documented house +
attached garage in the southern ~2/3, north tip unmodelled and stated.
Unchanged by stage 5, so footprint fit stays below the bar.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.5 | 2.5 | 3.20 | **HELD** |

Bar: mean >= 3.5, no category < 3, footprint fit >= 3 — mean and
footprint fit do not meet it. Ship-everything: HELD = below bar /
iterate, not withheld.

Stage-5 fixes verified: enlarged steep east cross gables now break
the single main-slope read, massive chimney centred in the north
gable front plane with two pots and coursing, half-timbering redone
in red-clay (roof-mat) geometric verticals/horizontals/diagonals in
east/south/north/west gables, opal arch windows pale with sidelights/
keystones (no longer black), three porch arches and batten door with
square opal window in geometry, south quadruple casement divided,
garage panelled door under a sloping shed roof in code.

Largest remaining discrepancy: the entry porch still reads in the
render as a terracotta shed slab over a dark arch, not a stone porch
under the continuing main roof slope (side arches not legible from
SE), half-timbering still reads as sparse red stick crosses rather
than brick patterning infilled with sandstone, and the pale opal
windows carry a heavy black cross muntin. The wrong-shape north
outline tip remains unmodelled, capping footprint fit at 2.5.

Regression check: stage 5 is additive over stages 1-3 — the old
garage gable roof (ridge 5.6 m), old porch shed and old cross-gable
roofs remain in geometry under/inside their replacements and may
poke through at unrendered north/west viewpoints; no SE-render
regression in massing/openings vs stage 3. Next round: suppress the
superseded stage 1-3 roofs/porch when building stage 5, stone-tone
the porch under the main slope, and densify half-timber infill.
