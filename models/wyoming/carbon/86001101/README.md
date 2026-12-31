---
nrhp_ref: '86001101'
name: Jack Creek Guard Station
address: Off FDR 452, Saratoga vicinity, Carbon County, Wyoming
listed: 1986-05
category: building
overture:
  gers_id: e91cef51-a989-4482-b13f-95a94f0123fa
  version: 1
  release: 2026-12-16.0
anchor:
- -107.1093218
- 41.27299925
status: finished
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
height:
  eave_m: 2.6
  total_m: 4.5
  note: Documented cabin about 14x16 ft with 7 ft porch cover. Eave 2.6 m, ridge 4.5
    m, chimney 5.05 m, estimated from the photos.
materials:
  text_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001101.pdf
  photos_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001101.pdf
  cache: goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/86001101-Text.pdf
    and 86001101-Photos.pdf (fetched 2026-12-30, paced; Section 7 read, photos viewed)
held_reason: null
---

# Jack Creek Guard Station (86001101)

## Match

Top candidate `e91cef51-a989-4482-b13f-95a94f0123fa` v1 named "Jack Creek Guard Station" (OSM, 33.9 m2, score 97.4, point-in-footprint, name-similarity 1.00). In the cabin frame (6 degrees) the outline is 7.3x4.6 m against the documented 16 ft cabin + 7 ft porch cover (7.0 m) by 14 ft (4.3 m). Hence `footprint_problem: none`.

Sculpt origin is the footprint ring vertex-mean `[-107.1093218, 41.27299925]`, never the
NRHP locator point. Overture release 2026-12-16.0 via the Wyoming match
file `wyoming-matches.json` records[86001101].

## Evidence

- Section 7: "The cabin consists of a single room dwelling, approximately 14 x 16 feet, with a gabled roof that extends out the front to form a porch cover 7 feet deep but with no porch floor, except for some makeshift boards; it is typical of the Rocky Mountain Cabin style... built over a concrete foundation, and constructed of sawn-end logs, with half-dovetail notching. The logs are axe hewn flat for about 1 1/2 feet at the ends to form neat, squared corners... chinked on the outside with concrete. The roof is covered with wood shakes. The entire exterior is stained in typical Forest Service California redwood."
- Section 7: "A single door accesses the right side of the east end of the cabin; and small, multi-paned glass, sliding windows are placed in its north, east, and south walls." "A chimney of yellow brick... sits inside the cabin, against the back (west) wall, and extends through holes cut in the floor and ceiling."
- Photos (1984-85): east front facing west with porch posts and antler skull on the gable (skull not modelled), south side facing north, dovetail corner detail, interior yellow-brick chimney and stove.

No Mapillary was used; the NPS nomination text and photos were sufficient.
No photo textures; the plain material texture carries the wall colour.

## Stages

- Stage 1: log cabin block with steep shake gable carried east over the open porch on two posts, makeshift porch boards.
- Stage 2: east door on the north side, small multi-paned east window, sliding windows north and south, yellow-brick chimney at the west wall through the roof.
- Stage 3: concrete foundation band, squared hewn corner posts, chinking shadow bands, porch beam and barge trim; clapboard-pattern texture carrying the California-redwood stain colour.

- Stage 5 (fix round): solid porch slab replaced by a few makeshift boards with gaps (no porch floor, per nomination), chimney recoloured/resized as yellow brick emerging through the roof at the west wall with mortar bands and a modest cap, seven log-course chinking bands at photo spacing with alternating squared hewn dovetail corner blocks, California-redwood stain and shake-toned roof kept (plain texture carries the colour); door on the right side of the east end and small multi-paned sliding windows checked in an east-front render.
`sculpt.py` takes no arguments and writes `rounds/stage-1.gltf`,
`rounds/stage-2.gltf`, `rounds/stage-3.gltf`, `rounds/stage-5.gltf`
and `candidate.gltf`; candidate is a byte-identical copy of stage 5. Rendered with
`pipeline/manual/render_fit.py` to `render.png` and compared against the
nomination photos.

## Judge

Independent stage-3 judge: mean 3.40 HELD, footprint_problem none (see `JUDGE.md`, unedited). Stage 5 above addresses its fixes in order; candidate is stage 5, **pending re-judge**. Known uncertainties: exact eave/ridge heights, chimney emergence point in the roof slope.

## Judge reviews

# Independent stage-3 judge — 86001101 Jack Creek Guard Station

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`326aeabbdc86ad53ccb5479225bcd9a7b6b1f068efc0bb99c29b65a8d95cf85a`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/86001101.txt`
  (Text/Photos PDFs alongside): single-room log cabin about 14 x 16 ft,
  gabled roof extending out the front (east) to form a 7 ft porch cover
  with no porch floor except makeshift boards, concrete foundation,
  sawn-end logs with half-dovetail notching and squared hewn corners,
  concrete chinking, wood-shake roof, California-redwood stain; single
  door on the right side of the east end; small multi-paned sliding
  windows north, east and south; yellow-brick chimney inside against the
  west wall, extending through floor and ceiling.
- Nomination photos `86001101-sheet.jpg` (1984-85): east front facing
  west with porch posts and antler skull on the gable (not modelled),
  south side facing north showing log courses, shake roof and porch,
  dovetail corner detail, interior yellow-brick chimney.
- `README.md`, `sculpt.py` (cabin block with eave 2.6 m, ridge 4.5 m,
  porch posts, full porch board slab 0-0.14 m, chimney at west wall to
  5.05 m in trim material, three chinking shadow bands, clapboard-pattern
  texture in redwood colour), and `render.png` viewed against the photos.

## Identity / footprint

Identity confirmed: named Overture candidate "Jack Creek Guard Station",
point-in-footprint, name-similarity 1.00, 33.9 m2, outline 7.3 x 4.6 m
against the documented 16 ft cabin + 7 ft porch cover (7.0 m) by 14 ft
(4.3 m).

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.4** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Porch floor: the render shows a solid cream porch slab/deck, directly
contradicting the documented "no porch floor, except for some makeshift
boards". Secondary: the chimney renders pale grey with an oversized cap
instead of yellow brick, and only three chinking bands stand in for the
many log courses visible in the south-side photo.

## Fixes, in order

1. Replace the solid porch slab with a few makeshift boards (or none),
   keeping the two porch posts and the roof carried over the porch.
2. Recolour/resize the chimney as yellow brick emerging through the roof
   at the west wall, with a modest cap.
3. Add log-course chinking bands at photo spacing and squared hewn
   corner detail; keep the California-redwood stain and shake-toned roof.
4. Check door (right side of east end) and small multi-paned sliding
   window sizes against the east-front photo in a matching render.

---

# Independent stage-5 re-judge — 86001101 Jack Creek Guard Station

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-5.gltf` (sha256
`c937ab426ed6215bdf740aa6b4b969ca1cf3b5977dcbc7f1acb0716d3bbc9890` for both;
stage-3 was `326aeabb…`, so the fix round is a real geometry change).

## Evidence viewed

- Nomination Section 7 and photos from the local NPS cache
  (`86001101.txt`, `86001101-sheet.jpg`, 1984-85): single-room log cabin
  about 14 x 16 ft, gable roof carried east over a 7 ft porch cover with no
  porch floor except makeshift boards, concrete foundation, sawn-end logs
  with half-dovetail notching and squared hewn corners, concrete chinking,
  wood-shake roof, California-redwood stain; door on the right side of the
  east end, small multi-paned sliding windows north/east/south, yellow-brick
  chimney inside against the west wall.
- `README.md` stage-5 notes and `render.png` against the photos: solid
  porch slab replaced by a few gapped makeshift boards, chimney recoloured/
  resized as yellow brick through the roof at the west wall with mortar
  bands and modest cap, seven log-course chinking bands with alternating
  squared corner blocks, redwood stain and shake-toned roof kept, east door
  and windows checked in the render.

## Identity / footprint

Identity confirmed: named Overture candidate "Jack Creek Guard Station",
point-in-footprint, name-similarity 1.00, 33.9 m2, outline 7.3 x 4.6 m
against the documented 16 ft cabin + 7 ft porch cover (7.0 m) by 14 ft
(4.3 m).

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.5** |

Verdict: **PUBLISHABLE** (bar: mean >= 3.5, no category < 3, footprint
>= 3 — met exactly; under ship-everything it ships either way, honestly
labelled).

## Largest discrepancy

Materials flatness: the roof renders as a uniform brown plane with no
shake texture, the window panes are brown rather than glassy, and the
chimney's yellow brick does not read at render scale. The cabin form,
porch, log courses and openings are all correct; it is surface reading,
not geometry, that holds materials at 3.0.

## Regression check

Stage 3 -> 5 compared: no regression or over-complication. Removing the
solid porch slab for gapped boards fixes the documented contradiction
directly, the added chinking bands stay at regular photo spacing without
multiplying detail, and the squared corner blocks match the dovetail
detail photo. Windows stay small, regular and multi-paned; nothing was
over-complicated in the fix round.
