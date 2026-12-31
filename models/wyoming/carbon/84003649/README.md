---
nrhp_ref: '84003649'
name: France Memorial United Presbyterian Church
address: 3rd and Cedar Sts., Rawlins, Carbon County, Wyoming
listed: 1984-05
category: building
overture:
  gers_id: 6402f2ce-f434-402d-8542-fc980115f81a
  version: 1
  release: 2026-12-16.0
anchor:
- -107.23788536
- 41.78791754
status: held
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
height:
  eave_m: 5.6
  total_m: 16.6
  note: 'Documented interior 30x50 ft, walls 2 ft. Stage 5: nave eave 5.6 m, ridge
    9.2 m, slim stone tower 8.6 m, slender belfry 11.6 m, narrow spire 16.6 m, estimated
    from the photos.'
materials:
  text_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003649.pdf
  photos_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003649.pdf
  cache: goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003649-Text.pdf
    and 84003649-Photos.pdf (fetched 2026-12-30, paced; Section 7 read, photos viewed)
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
---

# France Memorial United Presbyterian Church (84003649)

## Match

Top candidate `6402f2ce-f434-402d-8542-fc980115f81a` v1 named "France Memorial Presbyterian Church" (OSM, 259.4 m2, score 112.7, point-in-footprint, name-similarity 0.91). In the street-grid frame (16.3 degrees) the outline is a clean 15.0x17.2 m rectangle: the 9.1 m-wide nave (documented 30 ft interior, 2 ft walls) plus tower and the flat-roofed stone additions. Hence `footprint_problem: none`.

Sculpt origin is the footprint ring vertex-mean `[-107.23788536, 41.78791754]`, never the
NRHP locator point. Overture release 2026-12-16.0 via the Wyoming match
file `wyoming-matches.json` records[84003649].

## Evidence

- Section 7: "Constructed in 1882, the stone church... constructed of native stone quarried from the mountains north of the City of Rawlins. The walls are two feet thick with an interior space of 30 feet by 50 feet... Gothic Revival... pointed arches, lancet windows, and steeply pitched roofs."
- Section 7: "The building is constructed of locally quarried, rock-faced stone, laid in regular courses. The roof is gabled and the boxed cornice has small decorative brackets accenting the eaves on the primary facade. A stone watertable separates the stone foundation from the walls... Stone quoins and sills also provide a visual contrast."
- Section 7: "One of the dominant features of the building is its large square stone tower with three tiers. The highest portion, the third tier, is a wood structure with a ventilated lancet louvre on all four sides with a wood steeple. The lancet shaped windows on the north and east side of the second tier... Wood double doors on the east and north sides of the tower are recessed, and the lancet motif is also utilized here."
- Section 7: "The additions to the south and west are also constructed of stone but have flat roofs instead of a gable. Lancet windows were used in the addition to the west while double hung windows are part of the southern addition." Slate roof replaced with tin in 1899.
- Photos (winter 1983, view south; view southwest): tower at the north-east corner with white-painted wood belfry and steeple, large lancet in the north gable, low flat-roofed annex to the west.

No Mapillary was used; the NPS nomination text and photos were sufficient.
No photo textures; the plain material texture carries the wall colour.

## Stages

- Stage 1: steep-gabled stone nave (ridge north-south), three-tier tower with wood belfry and steeple at the north-east corner, low flat-roofed stone additions west and south filling the rectangle.
- Stage 2: recessed pointed tower doors east and north, second-tier lancets, belfry louvres on all four sides, large north-gable lancet, east-side nave lancets, paired lancets on the west addition, double-hung windows on the church-school addition.
- Stage 3: watertable band, tower tier bands and corner quoins, boxed-cornice brackets on the primary facade, addition parapet bands; stone texture carrying the rock-faced wall colour.

- Stage 5 (fix round): belfry/steeple rebuilt slender and white (2.6 m belfry, gabled lancet-louvre faces on all four sides, 2.3 m-base narrow spire), stone tower slimmed to 3.5 m square, quoins/tier bands/watertable toned to stone, gable-front lancet given tracery subdivision, stone lightened toward regular-coursed native stone (plain texture carries the colour), flat-roofed annexes lowered to 3.6 m against the south-view photo.
`sculpt.py` takes no arguments and writes `rounds/stage-1.gltf`,
`rounds/stage-2.gltf`, `rounds/stage-3.gltf`, `rounds/stage-5.gltf`
and `candidate.gltf`; candidate is a byte-identical copy of stage 5. Rendered with
`pipeline/manual/render_fit.py` to `render.png` and compared against the
nomination photos.

## Judge

Independent stage-3 judge: mean 3.10 HELD, footprint_problem none (see `JUDGE.md`, unedited). Stage 5 above addresses its fixes in order; candidate is stage 5, **pending re-judge**. Known uncertainties: exact split between west and south additions inside the rectangle, tower/nave heights from photos only.

## Judge reviews

# Independent stage-3 judge — 84003649 France Memorial United Presbyterian Church

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`7e31ba03255ca293786bf38a4675db75222155e7084f121cb3d33b271c9f9c0c`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003649.txt`
  (Text/Photos PDFs alongside): 1882 native-stone Gothic Revival church,
  2 ft walls, interior 30 x 50 ft, rock-faced stone in regular courses,
  gabled roof, boxed cornice with small brackets, stone watertable,
  quoins and sills; large square three-tier stone tower, third tier wood
  with ventilated lancet louvre on all four sides and a wood steeple;
  second-tier lancets north/east; recessed wood double doors east/north;
  flat-roofed stone additions south (double-hung) and west (lancets).
- Nomination photos `84003649-sheet.jpg` (winter 1983, view south; view
  southwest): tower at the corner with a slender white-painted wood
  belfry and narrow spire rising well above the nave, large tracery
  lancet in the gable front, low flat-roofed annex beside the church.
- `README.md`, `sculpt.py` (nave 9.1 x 15.0 m, eave 5.6 m, ridge 9.2 m;
  tower 4.0 x 4.0 m to 8.6 m, belfry box to 11.4 m, pyramid steeple
  11.4-16.4 m; flat additions 3.9 m; brown stone texture, cream trim),
  and `render.png` viewed against the photos.

## Identity / footprint

Identity confirmed: named Overture candidate "France Memorial
Presbyterian Church", point-in-footprint, name-similarity 0.91,
259.4 m2, clean 15.0 x 17.2 m rectangle in the street-grid frame,
consistent with the 9.1 m nave (30 ft interior plus 2 ft walls) plus
tower and flat-roofed additions.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.5 |
| Features | 2.5 |
| Materials/color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.1** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Steeple/belfry form: the render's broad cream pyramid (4.1 m square base,
5.0 m tall) on a plain belfry box reads as a solid cap, whereas the
photos show a slender white wood belfry with gabled louvre faces and a
narrow spire. The tower also reads too wide/heavy against the nave, and
the cream quoins/tier bands are stronger than the stone contrast in the
photos.

## Fixes, in order

1. Rebuild the belfry/steeple slender and white: narrower belfry with
   gabled lancet-louvre faces on all four sides and a narrow spire,
   matching the photo silhouette; reduce the pyramid base.
2. Slim the stone tower slightly and tone the quoins/tier bands toward
   the rock-faced stone so they read as stone contrast, not cream trim.
3. Give the gable-front lancet its tracery subdivision and check the
   nave/addition split and annex height against the south-view photo.
4. Lighten/vary the stone colour from uniform brown toward the
   regular-coursed native stone.

---

# Independent stage-5 re-judge — 84003649 France Memorial United Presbyterian Church

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-5.gltf` (sha256
`a6322d06a65413fe031c435f5e2f1ce3d3472681975f586791b5960f945175ca` for both;
stage-3 was `7e31ba03…`, so the fix round is a real geometry change).

## Evidence viewed

- Nomination Section 7 and photos from the local NPS cache
  (`84003649.txt`, `84003649-sheet.jpg`, winter 1983): 1882 rock-faced
  native-stone Gothic Revival church, 30 x 50 ft interior, 2 ft walls,
  lancet windows, boxed cornice with brackets, watertable, quoins/sills,
  large square three-tier stone tower with wood third tier (ventilated
  lancet louvre on all four sides) and wood steeple, recessed tower doors
  east/north, flat-roofed stone additions west (lancets) and south
  (double-hung). Photos show a slender white belfry and narrow spire.
- `README.md` stage-5 notes and `render.png` against the photos: belfry
  rebuilt slender/white at 2.6 m with gabled louvre faces, spire narrowed
  (2.3 m base, 16.6 m total), stone tower slimmed to 3.5 m square,
  quoins/bands toned to stone, gable lancet tracery added, annexes lowered
  to 3.6 m.

## Identity / footprint

Identity confirmed: named Overture candidate "France Memorial Presbyterian
Church", point-in-footprint, name-similarity 0.91, 259.4 m2, clean
15.0 x 17.2 m rectangle consistent with the 9.1 m nave plus tower and
flat-roofed additions.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.3** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Steeple silhouette: the stage-5 belfry is correctly slender, but the spire
above it still renders as a broad tan cone, where the photos show a narrow
white spire only modestly wider than the belfry. The stone also remains a
uniform brown with no coursing variation, and the belfry louvres read as
dark slots rather than white gabled faces.

## Regression check

Stage 3 -> 5 compared: no regression. Tower slimming, toned quoins and
lowered annexes all move toward the photos; lancets stay regular, tracery
was added only to the gable-front window, and no detail was multiplied
elsewhere. The remaining error is the spire's width/colour (a silhouette
detail, statue-vs-spire class), not over-complication.
