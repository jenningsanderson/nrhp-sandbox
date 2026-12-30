---
nrhp_ref: '13000212'
name: Holy Name Catholic School
state: wyoming
county: Sheridan
city: Sheridan
address: 121 S. Connor St.
gers_id: 97be2a52-eeff-406d-9d9d-00250b4ccb8c
annex_gers_id: 88e6201e-d6cc-4c79-9b64-9cf3327d176c
status: held
lon: -106.9524407
lat: 44.79790705
eave_height_m: 8.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000212
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; complex: 1952 annex modelled by dimension-anchored
    inference inside merged annex+1975-church outline (church unmodelled); 1914 depth
    short of documented'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.9524407
  lat: 44.79790705
  method: footprint-ring-vertex-mean (sculpt origin, 1914 footprint)
  verified: false
  footprint_source: overture 2026-12-16.0; annex rectangle inside 88e6201e v2 (see
    below)
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000825c3d82f6bc5ac028caef7e26664640825c3d82f6bc5ac04a35fd231d6646400d946f11f3bc5ac04a35fd231d6646400d946f11f3bc5ac028caef7e26664640825c3d82f6bc5ac028caef7e26664640
  bbox:
  - -106.9525457
  - 44.7977643
  - -106.9523357
  - 44.7980498
publishable: false
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; complex: 1952 annex modelled by dimension-anchored inference
  inside merged annex+1975-church outline (church unmodelled); 1914 depth short of
  documented'
gers_ids:
- 97be2a52-eeff-406d-9d9d-00250b4ccb8c
- 88e6201e-d6cc-4c79-9b64-9cf3327d176c
---

# 13000212 - Holy Name Catholic School

Bespoke `sculpt.py`, clean standalone, no arguments, builds stage 5
exactly to `candidate.gltf`; `rounds/stage-5.gltf` is a hash-identical
copy (md5 1ef68d4dad7c5c94a5163d9b6351489b). `render.png` re-rendered
from the nomination-photo viewpoint (NW: 1914 west/north elevations
foreground, 1952 annex west/north elevations across the driveway/play
area at true ~73 m separation) and visually compared. No generator/
photo textures. JUDGE.md/index/county files untouched this round.

## Evidence
NPS Text Section 7 read and photos in Text PDF viewed (west facade,
SW corner, south elevation, annex west/north elevations; Photos PDF
itself not digitized): 1914 two-story red-brick school 75 ft EW x
60 ft NS, raised basement, sandstone sill course, dark-brick quoins,
hip-on-clipped-gable roof (NS gable axis, hip to west, clipped gables
N/S, knee braces), west three-bay facade with 1983 full-width entry
addition ~16 ft deep, parapet/central gable/concrete cross, paired
segmental-arched window, 1-over-1 triples on N/S, east fire escapes/
chimney; 1952 International-style annex 109 ft NS x 138 ft EW, flat
roof, west six-bay facade with central entry/concrete enframement,
ribbon windows north/south, east chimney.

## Match decision / footprintProblem
1914: 97be2a52 v1, 16.6x31.6 m rectangle at NW block corner
(Connor/Works). footprintProblem: wrong-shape — NS ~13 m longer than
documented 60 ft facade, EW ~6 m shorter than 75 ft depth, southern
extension over parking unmodelled; stage 5 models the documented
60-ft facade width in the northern portion, depth footprint-limited.
1952 annex stage-5 identification: candidate **88e6201e v2** (named
Holy Name Catholic Church, merged annex + 1975 church) outline
south/west edges anchor a rectangle lon -106.952626..-106.952100
(41.5 m = 136 ft) x lat 44.796804..44.797104 (33.2 m = 109 ft)
matching documented 138x109 ft; the curved NE protrusion beyond it is
the 1975 church (published location 44.797036,-106.952319 inside it)
and is **not** modelled. Annex rectangle is defensibly separable, is
recorded in FOOTPRINTS with `modelledPortion`, and both contributing
buildings are now modelled; complex-partial only in that the church
protrusion and 1914 depth remain unresolved. Named candidate 56ea8401
(~190 m SE) remains rejected.

## Stages / stage-5 fixes
Stages 1-3 as before (stage 3 HELD, mean 2.40: massing 2.5, openings
2.5, features 2.5, materials 3.0, footprint 1.5). Stage 5 addresses
the largest discrepancy by modelling the 1952 annex (above) with west
six-bay facade, entry enframement/doors/steps, narrow spandrel bays,
aluminum cross, north/south ribbons, south concrete panel, east
chimney/fire-escape door. 1914 fixes: documented facade width, custom
hip-on-clipped-gable roof facets with knee braces, parapet/central
gable/cross/frieze legible from west, paired arched window + small
paired side-bay windows, entry door/sidelights/steps, quoins flush
dark brick (accent) instead of protruding white cubes, classroom
windows as regular subdivided triples with decorative headers/sills,
stair singles, basement casements, inset foundation (no plinth
overshoot), east fire-escape platforms/rails/stair runs, chimney.

## Regression / detail check
Openings regular: triples evenly spaced both floors/elevations, annex
bays/ribbons evenly spaced, no irregular overlaps; silhouette checked
(cross, chimney, clipped gables, knee braces; no dormers/spires);
geometry inside footprints except evidenced entry steps, fire-escape
platforms/stairs and eaves; south egress shed modelled per text, north
shed omitted because it would overshoot the outline (gap below); no
unevidenced complexity.

## Gaps
1914 footprint depth short of documented 75 ft and southern rectangle
extension unmodelled; annex rectangle separation is dimension-anchored
inference inside a merged outline, church protrusion unmodelled;
entry-roof well for paired window approximated by hip roof; north
basement-egress shed omitted (outline); interior unmodelled.

## Judge reviews

# 13000212 — Holy Name Catholic School — Stage 3 Judge Review

Independent judge: separate critical judge, not the sculptor. Ship-everything/honest-quality rules apply: held models ship with scores recorded; a hold is not withholding.

Identity: complex-partial
footprintProblem: wrong-shape

## Evidence summary
NPS Text Section 7 and photos in Text PDF viewed (Photos PDF not digitized): 1914 two-story red-brick school 75x60 ft (22.9x18.3 m), raised basement, sandstone sill course, dark-brick quoins, hip-on-clipped-gable roof, rafter tails/knee braces, west three-bay facade with 1983 full-width entry addition, parapet central gable with concrete cross, paired segmental-arched window, 1-over-1 triples north/south, east fire escapes/chimney; plus 1952 International-style annex 109x138 ft. Two contributing buildings. Candidate verified byte-identical to rounds/stage-3.gltf (md5 ebac945f804d47e751567dba98260ca7).

## Scores
| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 1.5 |
| Mean | 2.40 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.40 vs required >=3.5; categories below 3: Massing, Openings, Features, Footprint; footprint 1.5 vs required >=3. Provisional/reassigned/merged identity, inferred form, unmodelled principal resources, or footprint fit <3 cannot be passed on component appearance.

## Largest discrepancy
The 1952 annex — larger than the 1914 school and one of only two contributing buildings — is entirely unmodelled, and the chosen footprint is dimensionally wrong in both axes (16.6x31.6 m vs documented 22.9x18.3 m, extending south over parking). This is a partial model on a provisional merged rectangle, not the listed property.

## Other discrepancies
- Modelled block proportions are squarish/deep rather than 75-ft-wide facade by 60-ft depth; entry addition, parapet gable and cross are pushed to the rear in render and barely read.
- Quoins render as protruding white cubes down the corner, not dark-brick quoin motifs; windows are oversized dark slabs without 1-over-1 subdivision or decorative headers.
- Hip-on-clipped-gable roof reads as a plain broad hip; knee braces/rafter tails and fire escapes are token rails. Pale foundation slab overshoots the footprint in render (thin box in sculpt.py, but visually a plinth).

## Fixes
- Model the 1952 annex from Section 7/photos with a defensible footprint separation, or keep complex-partial held with annex explicitly missing.
- Rematch/correct the 1914 footprint to 22.9x18.3 m orientation and position; remove the south parking extension from the claimed outline.
- Fix quoins to flush dark brick, subdivide windows, and make entry addition/parapet/cross and clipped gables legible from the west.

## Re-judge (stage 5)

Independent critical re-judge: separate judge, did not sculpt or fix this model. Candidate verified hash-identical to `rounds/stage-5.gltf` (md5 `1ef68d4dad7c5c94a5163d9b6351489b`). Read README, stage-3 judge review, `sculpt.py`, and `render.png` against the cached evidence (NPS Text Section 7 and photos in the Text PDF; Photos PDF not digitized). No new NPS fetch.

Identity: complex-partial, substantially resolved — both contributing buildings are now modelled: the 1914 school on footprint 97be2a52 v1 and the 1952 annex as a dimension-anchored rectangle (41.5x33.2 m vs documented 138x109 ft) inside merged footprint 88e6201e v2, with the curved NE protrusion identified as the unmodelled 1975 church. That separation is defensible inference, not a surveyed split, and the 1914 footprint remains dimensionally wrong.
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.10 vs required >=3.5; Footprint 2.5 is below 3 (required >=3, and no category may be below 3). Modelling the annex removes the stage-3 "principal resource missing" failure, but a wrong-shape 1914 footprint plus an inferred annex separation cannot be passed on component appearance. Ship-everything/honest-quality applies: held, with scores recorded.

## Largest remaining discrepancy

The 1914 footprint is still the wrong shape and the model is footprint-limited by it: 97be2a52 is 16.6x31.6 m against the documented 75x60 ft (22.9x18.3 m) school, so stage 5 models the documented 60-ft facade width in the northern portion but the modelled depth including the 1983 entry addition is only ~16.4 m, roughly 6.5 m short of the documented 75-ft depth, and the footprint's southern extension over parking is claimed in the outline but unmodelled. The roof, classroom triples, and fire escapes are therefore compressed into a shallower block than the nomination describes. Secondary to that, the annex rectangle inside 88e6201e is dimension-anchored inference: its south/west edges and dimensions match Section 7 well and excluding the 1975 church protrusion is correct, but the exact annex/church division line is unverified.

Improved / regressed per stage-5 fix:
- 1952 annex modelled (west six-bay facade, concrete entry enframement/doors/steps, spandrel bays, aluminum cross, north/south ribbons, south concrete panel, east chimney/fire-escape door) at true ~73 m separation: improved — the largest stage-3 discrepancy is addressed and both contributing buildings now exist. In render.png the flat annex roof's triangulated dark top reads as a shallow pyramid/hip, which undersells the International-style flat roof even though the geometry is a flat box.
- 1914 documented facade width, custom hip-on-clipped-gable facets with knee braces, parapet/central gable/cross/frieze: improved — clipped gables and cross now exist in geometry, though at render distance the 1914 building is tiny in frame and the west facade barely reads; a closer render would evidence this better.
- Quoins flush dark brick instead of protruding white cubes, subdivided triple windows with headers/sills, paired arched window, entry door/sidelights/steps, inset foundation: improved — openings are now regular, subdivided, and evenly spaced; quoin boxes still project slightly at corners rather than sitting truly flush.
- East fire-escape platforms/rails/stair runs and chimney: improved over token rails.
- Regressed / new concerns: none material. The north basement-egress shed is omitted to avoid overshooting the outline (honestly gapped in README); the entry-roof well for the paired window is approximated by the hip roof.

Regression / detail check: openings regular on both buildings (1914 triples both floors/elevations, annex bays/ribbons evenly spaced, no irregular overlaps); silhouette checked — cross, chimneys, clipped gables, knee braces present, no dormers/spires invented; geometry inside the claimed outlines except evidenced entry steps, fire-escape platforms/stairs, and eaves. No unevidenced complexity added; if anything the annex roof plane is under-detailed (no parapet coping distinction) for its size.

Next fixes:
- Rematch or correct the 1914 footprint to the documented 22.9x18.3 m orientation/position so depth is no longer footprint-limited, and remove the southern parking extension from the claimed outline (or explicitly record the modelled portion as is done for the annex).
- Verify the annex/church division inside 88e6201e against imagery or a site plan; keep the 1975 church excluded and labelled.
- Re-render closer to the 1914 west facade so parapet gable/cross/entry addition are judgeable, give the annex flat roof a legible parapet/coping edge, and add the north egress shed if a corrected footprint allows it.
