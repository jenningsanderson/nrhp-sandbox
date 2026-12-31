---
nrhp_ref: '99001727'
name: Paul Stock House
state: wyoming
county: Park
city: Cody
address: 1300 Sunset Drive
gers_id: 807b26e2-8dde-42df-aaf8-9ec2815a673c
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: main house only of 4 contributing; guest houses/garage
  no defensible footprints, not invented'
footprint_problem: one-of-several
footprint_evidence: wyoming-matches.json top candidate 807b26e2 named 'Paul Stock
  House', 0.4 m from NRHP point, 361.9 m2, height 5.39 m (Overture 2026-12-16.0, OpenStreetMap
  + Microsoft ML Buildings), identity firm; but bbox 21.3x27.1 m (70x89 ft) against
  documented widest 81x52 ft, and the outline's straight east edge fills the recessed
  facade patio, so the model subdivides the outline into north wing / central living-solarium
  / south wing with the patio recessed inside it. Listing has 4 contributing buildings;
  this footprint/model is the main house only, hence footprintProblem one-of-several
  (single value)
lon: -109.08109145
lat: 44.52332136
eave_height_m: 6.6
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001727
sculpt: sculpt.py
anchor:
  lon: -109.08109145
  lat: 44.52332136
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json candidate 1)
  version: 1
  wkb: 0103000000010000000d0000007115d56c2f455bc03bea9e2b00434640408b000231455bc01842cefbff424640e770adf630455bc054eaed2aff424640c95466ef31455bc006c36ff9fe4246406f3a13e431455bc04f33ee17fd424640517d8c5e32455bc0cd1253d8fb4246401c6aca0432455bc0c16ad1a7fa42464022895e4631455bc08cfbea05fa424640db94e12e31455bc0feea1626f8424640adeea2f92d455bc0fea25fb6f8424640e80654492e455bc05053cbd6fa424640d698c6e52e455bc0cda2c1b7fa4246407115d56c2f455bc03bea9e2b00434640
  bbox:
  - -109.0811993
  - 44.5231979
  - -109.0809311
  - 44.5234427
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; complex-partial: main house only of 4 contributing;
    guest houses/garage no defensible footprints, not invented'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001727 - Paul Stock House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view; east and SW views also rendered and viewed) and visually compared with the nomination east-front, south-side, and west rear-patio photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30 (paced, sequential, HTTP 200 both); Section 7 continuation (pp.8-13) read, exterior photos viewed (1999, Richard Collier: east front facade, west rear patio with curved solarium wall, south side two-story, a guest house, hilltop setting; remaining photo pages are interiors/plans). 1945-46, architect Leon Goodrich; 6,700 sq ft, 1-1/2-story Spanish Colonial Revival / Spanish Eclectic ranch, irregular H-shape — kitchen/dining wing the north leg, private bedroom/bath wing the south leg, 20x30 ft living room and curved window-walled solarium (west) between them; widest dimensions documented 81 ft long x 52 ft wide. Built into a hilltop: east facade one story, west side two stories (lower Stampede Room, office, servants' rooms). Hollow clay tile with swirl-patterned stucco, flat regularly laid mission-tile roof, prominent vigas, elaborated chimney tops, arcaded wing wall on the south with flagstone steps down to the separate office entrance, metal-strapped wood doors on the facade, tiled shed roof over the facade patio admitting formal access to both wings, kitchen-hall entrance on the facade, large picture windows west/north, casements elsewhere with marble sills, skylights over pantry/staircases, servants' outside door on the north side. Four contributing buildings: main house, two identical guest houses (SE/NE of the circular drive, stucco/flat roof/vigas/small patio), and a two-car garage/servants' quarters between the SE cottage and the main house. North elevation is not in the exterior photos; modelled from Section 7 text only.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[99001727] top candidate is 807b26e2-8dde-42df-aaf8-9ec2815a673c v1, named "Paul Stock House", 0.4 m from the NRHP point, 361.9 m2, height 5.39 m, sources OpenStreetMap + Microsoft ML Buildings — identity firm by name and position at 1300 Sunset Drive. Caveats: bbox 21.3 m (E-W) x 27.1 m (N-S), i.e. 70x89 ft against the documented 52x81 ft widest, and the outline's straight diagonal east edge fills the recessed facade patio between the wings (the west bulge does track the curved solarium). The model therefore subdivides the outline by hand into north wing, central living/solarium (east wall recessed to form the patio), and south wing projecting east, rather than sculpting the full polygon as house mass; an L-shaped east forecourt terrace at upper grade (z=3.0, lower floor z=0) makes the east read one story while west/south expose two, per text and photos — the terrace is a hill/forecourt abstraction, not a surveyed grade. Because the listing's other three contributing buildings are outside this footprint and unmodelled, footprintProblem is the single allowed value `one-of-several`; the oversize/patio-fill caveat is recorded in held_reason/footprint_evidence. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: north/central/south H masses with flat mission-tile roof caps, east forecourt terrace, recessed facade patio deck + tiled shed roof, arcaded south wing wall with tile coping. 2 Openings/features: east front kitchen-hall door + triple casement (north wing), bedroom casement (south wing), patio French doors/windows and wing doors, patio posts/steps; south side large/small upper casements and lower office/laundry doors/windows (photo 5 pattern); west curved-solarium picture glass both levels, sliding door, dining French doors/picture window, SW bedroom/office windows; north servants' door + casements (text only); wing-wall arch + flagstone steps; three chimney stacks. 3 Materials: mission-tile parapet coping strips on every mass edge, viga rows under east/south/west eaves, skylights, chimney tile caps, marble sills, foundation bands on exposed lower walls. Renders viewed: east view matches the facade photo composition (one-story wings, recessed tiled patio centre, arcaded wall at left/south); SE `render.png` shows two-story south side, vigas, arch and steps; SW view shows solarium glass both levels. Stucco texture carries the cream wall colour directly (no near-white texture wash); shaded render reads grey-beige.

## Palette / heights

Cream swirl stucco, terracotta mission tile, dark wood/metal accent. Heights photo-estimated: lower floor z=0, east grade/patio z=3.0, flat-roof eave 6.6 m, chimney caps 7.9 m (Overture height 5.39 m sits between the one-story east and two-story west exposures).

## Gaps / unmodelled complex members

Two guest houses and garage/servants' quarters (contributing) not modelled — main house only, per matched footprint. Stone perimeter wall, gate posts, circular drive, flagstone barbecue patio and landscaping not modelled; east terrace is an abstracted forecourt/hill block. Swirl stucco pattern, metal door strapping, hammered-metal light fixtures, and exact viga/chimney-top elaboration not modelled; solarium curve is two flat facets following the footprint bulge; north elevation openings are text-inferred, not photo-verified; wing-wall length/position inferred from front/south photos and extends slightly south of the footprint. No Mapillary needed; NPS photos were sufficient for east/south/west.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 3: mean 2.90 HELD (massing 2.5, openings 3.5, features 3.0,
materials 3.0, footprint fit 2.5), footprintProblem `one-of-several`
(single value, unchanged). Stage 5 (`rounds/stage-5.gltf` ==
`candidate.gltf`, sha256
5da7229e862eda7b669dc2fdca69ad09c377d2b5725eb8319d92f2e02f11a2bb;
stages 1-3 unchanged, hash-verified; `render.png` SE re-rendered,
east/SW also viewed): podium killed — east grade/patio are thin slabs
at patio level (z=3.0) with no blank terrace wall; envelope shrunk to
the documented 81x52 ft (24.7x15.8 m) inside the oversize outline;
flat roof is a pale deck with thin mission-tile edge coping only (no
terracotta field); stucco whitened; projecting vigas, elaborated
chimney tops (cap slab + smaller top + tile cap), 5-facet curved
solarium glazing both levels, flush skylights, protruding marble
sills, metal-strapped facade doors; arcaded wing wall pulled against
the SE house line as piers+lintel with a true open arch and tucked
steps. Guest houses/garage NOT modelled: extract check
(overture-wy-00039.json) found only two unnamed small buildings NE/SE
at ~60/66 m (4463ae60, 76 m2 L-shaped; 1a5a1eac, 55 m2 rectangular) —
not the documented identical pair — and no garage footprint between
the SE building and the main house, so the complex is not defensible
from the extract. Still complex-partial and HELD/pending-rejudge;
do not pass on main-house appearance alone. Anchor unchanged
(footprint ring vertex-mean, unverified).

## Judge reviews

# JUDGE — 99001727 Paul Stock House (stage 3)

Independent judge (did not sculpt), 2026-12-30. Evidence: nomination Section 7
text and exterior photos 1 (east facade), 3 (west curved solarium), 5 (south
side) from the shared Wyoming NPS cache; README/sculpt.py inspected;
render.png (SE) and render-0.png (east) viewed. Only this JUDGE.md created;
no sculpt.py/README/index edits. No Overpass used.
Candidate == rounds/stage-3.gltf verified: identical md5
`c68d75b6f316408c4ec2535535721a7c`; glTF extras carry
`held: true, stage: 3, footprintProblem: one-of-several`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything:
HELD = below bar / iterate, not withheld. A complex-partial model (main house
only) cannot PASS on the main house's appearance alone.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 3.5 | 3.0 | 3.0 | 2.5 | 2.90 | **HELD** |

## Identity check (separate from geometry)

FIRM for the main house. Matched footprint
`807b26e2-8dde-42df-aaf8-9ec2815a673c` is named "Paul Stock House", 0.4 m
from the NRHP point at 1300 Sunset Drive, Cody (Overture 2026-12-16.0,
OSM + Microsoft ML Buildings, 361.9 m2, height 5.39 m). Identity is not the
problem; completeness and outline fidelity are.

## Footprint problem

`one-of-several` — correct as the single value. The nomination counts **4
contributing buildings**: main house, two identical guest houses (SE and NE
of the circular drive), and a two-car garage/servants' quarters between the
SE cottage and the main house. Only the main house is modelled; the other
three are absent, so the listing as a complex is not represented. Secondary
caveat, honestly recorded in README/held_reason: the outline is oversize
(bbox 21.3 x 27.1 m = 70 x 89 ft vs documented widest 81 ft long x 52 ft
wide — the E-W dimension is ~35% over) and its straight east edge fills the
recessed facade patio. Subdividing it into H masses with the patio recessed
inside is the right response, but the masses still inherit the oversize
envelope, and the east terrace block plus the arcaded wing wall (extending
south of the footprint) sit outside the outline altogether.

## Evidence summary

1945-46, Leon Goodrich; 1-1/2-story Spanish Colonial Revival / Spanish
Eclectic ranch, irregular H (kitchen/dining north leg, bedroom/bath south
leg, 20x30 ft living room + curved window-walled west solarium between),
built into a hilltop so the east facade is one story and the west two.
Hollow clay tile, swirl-patterned stucco, flat regularly laid mission-tile
roof, prominent vigas, elaborated chimney tops, arcaded south wing wall with
flagstone steps to the office entrance, metal-strapped facade doors, tiled
shed roof over the facade patio, kitchen-hall entrance, picture windows
west/north, casements with marble sills elsewhere, skylights over
pantry/staircases. Photo 1: white stucco one-story east front, thin tile
roof edge, recessed patio under a tiled shed roof between plain wing walls,
single casement in the south wing, door + triple window in the north wing,
arcaded wall at the far south. Photo 5: two-story south wall, upper
large/small/small/large casements, two lower doors + two windows, wing-wall
arch at the east end, chimneys with elaborated tile tops. Photo 3: genuinely
curved solarium wall, both levels glazed.

Credit where due: the opening pattern is the model's strength — east facade
composition and the south large/small/small/large + lower door/window rhythm
match photos 1 and 5, and the H subdivision with recessed patio is the right
idea for a patio-filled outline.

## Largest remaining discrepancy

The model is a partial complex on an oversize envelope, and its invented
ground plane does more visual damage than any detail adds: the L-shaped east
forecourt is a ~3 m blank beige podium wall fronting the facade and wrapping
the south-east, where photo 1 shows the house meeting driveway/patio grade
with no such plinth. Combined with whole-footprint terracotta roof slabs
(photo 1/5 show a flat roof read mainly as a thin tile edge, not a vast
pitched-looking tile field — the east render reads almost hipped), grey-beige
walls against the photos' white swirl stucco, black-slab skylights, dot-sized
vigas, plain box chimneys without elaborated tops, a two-facet solarium
instead of photo 3's curve, and a detached arcaded wall whose black arch
reads as a door to a terrace block — the main house is recognisable in plan
and fenestration but not yet in presence, and three of the four contributing
buildings are missing entirely. That combination, not any single detail,
keeps it below the bar.

## Regression / detail check

Stage 3 additions (coping strips, viga rows, skylights, chimney caps, sills,
foundation bands) are present in code but mostly sub-legible or counter-
productive in render: vigas render as dark dots, skylights as overscale black
slabs on the tile field, sills invisible, coping merges into the roof slab.
No stage-1/2 geometry was cured by stage 3; the podium, roof read, and
oversize proportions are stage-1 decisions still standing. North elevation
openings are text-inferred (no photo) — acceptable, but unverifiable.
Anchor is footprint ring vertex-mean, unverified, correctly never the NRHP
point.

## Specific fixes (next round, in order)

1. Represent the complex or explicitly re-scope: model the two guest houses
   and garage/servants' quarters (stucco, flat roof, vigas, small patio;
   garage doors original) on their own footprints, or keep HELD as
   complex-partial — do not pass on main-house appearance alone.
2. Kill the podium: replace the blank terrace block with a grade treatment
   that meets the east facade at patio/driveway level and falls away west/
   south without a 3 m blank wall; pull the arcaded wing wall back inside/
   against the house line with a true open arch and steps to the office door.
3. Shrink the envelope toward the documented 81 x 52 ft: the E-W oversize
   (south wing projecting to the outline's east edge) is the worst offender;
   keep the patio recess but narrow the wings/central mass within the outline
   rather than filling it.
4. Roof: flat roof with a thin mission-tile edge/parapet coping only — remove
   the full terracotta cap read, shrink/remove black skylight slabs to flush
   skylights, and whiten walls toward cream/white swirl stucco.
5. Features at legible scale: projecting vigas, elaborated chimney tops,
   curved (multi-facet) solarium glazing both levels, casement divisions and
   marble sills that read, metal-strapped door treatment on the facade.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix), 2026-12-30. Evidence: stage-3
judge above (2.90 HELD), README nomination Section 7 summary/photos and
stage-5 fix note, `sculpt.py`, SE `render.png` viewed. No Overpass used.
Candidate == `rounds/stage-5.gltf` verified by sha256
`5da7229e862eda7b669dc2fdca69ad09c377d2b5725eb8319d92f2e02f11a2bb`
(both files); glTF extras: `held: true, stage: 5,
footprintProblem: one-of-several, status: pending-rejudge`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD = below bar / iterate, shipped honestly labelled,
not withheld; a complex-partial model cannot PASS on the main house alone.

Identity: FIRM for the main house — matched footprint
`807b26e2-8dde-42df-aaf8-9ec2815a673c` is named "Paul Stock House",
0.4 m from the NRHP point at 1300 Sunset Drive, Cody (361.9 m2).
footprintProblem: `one-of-several` (single value, unchanged, correct).
The nomination counts 4 contributing buildings (main house, two identical
guest houses, garage/servants' quarters); only the main house is modelled.
The stage-5 extract check found only two unnamed, non-identical small
buildings NE/SE and no garage footprint, so modelling the rest from that
extract would be invention — honestly HELD, not cured. Secondary caveat
stands: outline bbox 21.3 x 27.1 m vs documented 81 x 52 ft and its east
edge fills the recessed patio; stage 5 shrinks the envelope to the
documented size inside it, which is the right response.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.0 | 2.5 | 3.20 | **HELD** |

Stage-5 fixes verified in render/code: podium killed (thin patio-level
slabs, no blank terrace wall), flat roof now a pale deck with thin
mission-tile edge coping instead of a terracotta field, projecting vigas
legible under the eaves, elaborated chimney tops, flush skylights,
5-facet solarium, south two-story fenestration retained. Massing,
features each +1.0/+0.5 over stage 3; openings held.

## Largest remaining discrepancy

Completeness, then presence: three of four contributing buildings are
still absent, so the listing as a complex is unrepresented — that alone
keeps footprint fit at 2.5 and the verdict HELD regardless of the main
house. On the main house, walls still render grey-beige against the
photos' white/cream swirl stucco, the east patio slab now floats and
projects well beyond the facade like a diving board, and the tiled patio
shed roof reads as an overscale flat terracotta plane.

## Regression check

No stage-3 strength lost: east recessed patio, south large/small
casement rhythm and lower doors, H subdivision all retained; vigas,
chimneys, skylights and roof read genuinely improved. New/remaining
detail faults: arcaded wing wall is not legible as an open arch in the SE
render (steps rise to a blank grey block), marble sills/strapped doors
sub-legible at this scale, solarium curve only partly visible from SE.
Anchor unchanged (footprint ring vertex-mean, unverified, never NRHP
point). Next: model guest houses/garage only from defensible footprints
or keep HELD complex-partial; whiten stucco; trim/float-fix east slab;
make the arch read.
