---
nrhp_ref: '83002322'
name: Brick, Frank J., House
state: idaho
county: jerome
city: Jerome
address: 300 N. Fillmore St.
gers_id: 529f2129-fa44-4346-a50d-9dc841fb099c
overture_version: 4
status: finished
held_reason: null
lon: -114.5087307
lat: 42.726241099999996
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002322
sculpt: sculpt.py
anchor:
  lon: -114.5087307
  lat: 42.726241099999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f911bf628da05cc059b85109f45c4540522c126e8da05cc016bd5301f75c4540576aacb390a05cc07cca7be6f65c4540fd4f59a890a05cc0bfc579eef35c4540f911bf628da05cc059b85109f45c4540
  bbox:
  - -114.5088319
  - 42.7261942
  - -114.5086295
  - 42.726288
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002322 — Brick, Frank J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story lava-rock house approx 34x39 ft on full basement, shingled gable roof E-W with flared eaves, tall interior stone chimney, centered shed dormer on south roof from ridge, shingled gables/dormer, outset enclosed porch 8x14 ft offset left on south with tapered square columns and concrete coping, concrete stoop west, two fixed horizontal dormer windows, double-hung stone-section windows with flush concrete lintels, large centered tripartite window on west wall, low shed frame porch 10x24 ft on east. Photos: view from west and southwest.

## Match decision

Point-in-footprint; outline 16.6x10.4 m merges main block with south enclosed porch and east frame porch, so documented 11.9x10.4 m house modelled inset with porches at documented scale, not filled to outline. Chosen 529f2129-fa44-4346-a50d-9dc841fb099c v4 score 90.0, dist 0.0 m,
area 163.6 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5087307, 42.7262411), never the NRHP point
(-114.50873822799997, 42.72626246400006).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.4 m / total 6.4 m from documented dimensions
and photo proportion. Wall [0.3, 0.26, 0.22, 1], roof [0.32, 0.29, 0.26, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Porch enclosure glazing simplified to plain dark panels; purlin/bracket ends not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002322

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 163.6 m2 outline (16.6x10.4 m) merges house with south enclosed and east frame porches, so exact extent/placement is unverified and footprint fit is capped; west tripartite window renders as one large dark pane, not 12/1 centre flanked by narrower sections.
footprintProblem: too-big

1.5-story lava-rock massing, E-W gable, centred south shed dormer with two horizontal windows, stone chimney and both porches read correctly against west/southwest photos; openings are plain dark sash and shingled gables/dormer are not materially distinct from stone walls.

Fix round (stage-5): west window rebuilt as tripartite (wide centre sash flanked by narrow sections with trim mullions); shingle roof/gable/dormer colour darkened so shingled gables read distinct from lava-rock walls. Merged outline still caps footprint fit.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Shed-dormer windows lie sunk in the roof slope rather than on a vertical dormer face, and the east frame porch reads as a blank beige block; mean remains below the 3.5 pass bar.
footprintProblem: merged

Re-judged candidate.gltf (z-buffered texture-aware S/N/E/W/plan/iso renders vs Section 7 and west/southwest photos): west tripartite window is now rebuilt with narrow flanking sections and trim mullions, and darkened shingle gables/dormer read distinct from lava-rock walls, so the stage-5 fix landed. Documented house plus south/east porches fill the merged 163.6 m2 outline at documented scale with no demoted slab, so footprint fit is no longer capped, but plain sash, sunk dormer openings and blank porch walls keep openings/features/materials at 3.

Fix round (stage-6): shed dormer face brought down-slope to a tall vertical shingled face with the two horizontal sixteen-pane windows proud on it, pale frames, entablature heads and outset sills; east frame porch and south enclosed porch changed from blank trim to wall material with framed openings on east/south/north faces, coping bands and corner posts. Candidate = rounds/stage-6.gltf, reproduced by `python3 sculpt.py`.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Dormer face reads as a pale trim panel rather than shingled, porch walls use the stone wall material rather than frame/light-gray woodwork, and purlin/bracket ends are absent; placement inside the merged house-and-porches outline remains approximate.
footprintProblem: none

Stage-6 fix verified in z-buffered texture-aware front/end/plan renders of candidate.gltf (= rounds/stage-6.gltf): the shed dormer now presents a tall vertical face with two horizontal multi-pane windows proud on it with pale frames and heads/sills, and the east frame porch and south enclosed porch have framed openings on their exposed faces with coping bands and corner posts instead of blank walls. The west tripartite window, 1.5-story lava-rock massing, E-W shingled gable, darkened shingle gables/dormer against stone walls, and stone chimney remain without regression; materials and footprint fit stay at 3 for the generic coursed texture/porch material and merged-outline placement.
