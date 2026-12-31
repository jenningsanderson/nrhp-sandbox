---
nrhp_ref: '84003656'
name: Hugus Hardware
address: 123 E. Bridge St., Saratoga, Carbon County, Wyoming
listed: 1984-04
category: building
overture:
  gers_id: ba7eb589-9044-45e8-adf4-51bff044e203
  version: 2
  release: 2026-12-16.0
anchor:
- -106.80651207
- 41.4545595
status: held
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
height:
  eave_m: 7.6
  total_m: 8.2
  note: 'Stage 5: two-story eave 7.6 m, cornice/sloped roof 8.2 m; one-story false-front
    parapet 7.4 m over subordinate 6.0 m gable; later attachments 3.6-3.8 m. Estimated
    from photos; the footprint ML height of 5.0 m covers the merged outline.'
materials:
  text_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003656.pdf
  photos_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003656.pdf
  cache: goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003656-Text.pdf
    and 84003656-Photos.pdf (fetched 2026-12-30, paced; Section 7 read, photos viewed)
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
---

# Hugus Hardware (84003656)

## Match

Top candidate `ba7eb589-9044-45e8-adf4-51bff044e203` v2 named "Shivey Hardware Company" (OSM+Microsoft ML, 1123.1 m2, ML height 5.0 m, score 103.5, point-in-footprint, name-similarity 0.54). Identity verified from the nomination itself, which calls the building "Shively Hardware" throughout: "Hugus put up the building presently known as Shively Hardware in 1889" and Edward Shively bought the business in 1925 -- "Shivey" in Overture is a spelling variant of the same Bridge/River corner building. The L-shaped 44.4x36.7 m outline also takes in the mechanics shop and warehouses south of the historic pair, so `footprint_problem: too-big`; the historic pair is modelled along the north (Bridge St.) strip and the warehouse mass low and plain.

Sculpt origin is the footprint ring vertex-mean `[-106.80651207, 41.4545595]`, never the
NRHP locator point. Overture release 2026-12-16.0 via the Wyoming match
file `wyoming-matches.json` records[84003656].

## Evidence

- Section 7: "Shively Hardware actually consists of two buildings constructed in different years; the original one-story mercantile/hardware was built in 1888 while the two-story portion was constructed in 1889 [1899 in the continuation sheet]. As attached-row buildings... some of the original storefront windows along Bridge Street have been covered recently with masonite siding. The one-story frame 1888 building with false front or wood parapet has one of the few unaltered storefronts that remain in Saratoga."
- Continuation sheet: one-story section -- "Corrigated metal roofing now covers the moderately pitched gable. Painted clapboard siding... The large storefront windows divided into six panes, recessed double doors, and transom... Decorative recessed wood panels located below the windows... A large overhang constructed of corrigated metal and supported by very large plain wood brackets obscures part of the north side of the building... the addition has fixed windows with a large double wood panel door that faces River Street."
- Continuation sheet: two-story section -- "The first floor's primary facade which faces Bridger [Bridge] Street consists of iron pilasters with large display windows and accompanying transoms and lower window panels located beside two recessed entrys... now only one entry remains on the east side of the facade. Metallic siding manufactured to look like brick covers the second story and all sides... The fenestration on the second floor is paired, the double hung sash has 1 over 1 lights. The windows on the east side of the primary facade are noticeably larger than the other four windows... A slightly elevated metal cornice with dentil molding, large paired brackets, and wood bull's eye decorate blocks... The west side wall is stepped while the east wall is not."
- Section 8: the business "now includes all three sections of the original Hugus building as well as a mechanics shop and two warehouses" -- the south mass inside the footprint.
- Photos (Feb 1984, captions "Shively Hardware"): River St. side and Bridge/River corner views, Bridge St. front with masonite-covered storefront bays, paired upper windows, bracketed cornice, one-story section with bracketed overhang beyond. Signage abstracted, lettering not modelled.

No Mapillary was used; the NPS nomination text and photos were sufficient.
No photo textures; the plain material texture carries the wall colour.

## Stages

- Stage 1: two-story sloped-roof block west, one-story gabled block east behind its false-front parapet, low plain warehouse mass south inside the too-big L-shaped footprint.
- Stage 2: iron pilasters, display windows with transoms and lower panels, single remaining recessed entry, paired 1/1 upper windows with the larger east pair, covered west windows; one-story six-pane storefront, recessed double doors and transom, recessed lower panels, River St. windows and storage double door.
- Stage 3: elevated metal cornice with dentils, paired brackets and bull's-eye blocks; corrugated overhang on large plain brackets over the one-story front; parapet cap, abstracted sign band, foundation bands; brick-pattern texture for the metal brick-look siding carrying the wall colour (the one-story clapboard is approximated by the same texture).

- Stage 5 (fix round): one-story false-front parapet raised to 7.4 m with sign band, gable behind lowered/subordinate, bracketed corrugated overhang enlarged; Bridge St. frontage rebalanced (two-story 18 m, one-story 14 m, low plain later attachment east, warehouse/mechanics mass low/plain/distinct south) so neither historic block fills the 44 m outline; paired 1/1 upper windows enlarged with the east pair larger, documented masonite bays covered instead of glazed (one east display bay glazed), dentil/paired-bracket/bull's-eye cornice strengthened; painted-clapboard one-story section separated from the metal brick-look two-story section (plain brick texture carries the two-story colour).
`sculpt.py` takes no arguments and writes `rounds/stage-1.gltf`,
`rounds/stage-2.gltf`, `rounds/stage-3.gltf`, `rounds/stage-5.gltf`
and `candidate.gltf`; candidate is a byte-identical copy of stage 5. Rendered with
`pipeline/manual/render_fit.py` to `render.png` and compared against the
nomination photos.

## Judge

Independent stage-3 judge: mean 2.40 HELD, footprint_problem too-big (see `JUDGE.md`, unedited). Stage 5 above addresses its fixes in order; candidate is stage 5, **pending re-judge**. Known uncertainties: exact division of the 44 m Bridge St. frontage between the two historic sections and later attachments, warehouse extent/heights.

## Judge reviews

# Independent stage-3 judge — 84003656 Hugus Hardware

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`4a9e893fab755a98d0c04a880005be4d72e02753211b83a139fd7531feda0135`).

## Evidence viewed

- Nomination Section 7 and continuation sheet in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003656.txt`
  (Text/Photos PDFs alongside): two attached-row buildings — one-story
  1888 frame mercantile with false front/wood parapet, moderately pitched
  corrugated-metal gable, painted clapboard, six-pane storefront windows,
  recessed double doors and transom, recessed panels below windows, large
  corrugated overhang on very large plain wood brackets; two-story
  1889/1899 frame building, sloped roof, iron pilasters, large display
  windows with transoms/lower panels, one remaining recessed entry,
  metal brick-look siding, paired 1/1 upper windows (east pair larger),
  elevated metal cornice with dentils, paired brackets and bull's-eye
  blocks; some Bridge St. storefront windows covered with masonite.
  Section 8: complex also includes a mechanics shop and two warehouses.
- Nomination photos `84003656-sheet.jpg` (Feb 1984, "Shively Hardware"):
  tall false-front parapet with signage over the storefront, bracketed
  overhang, Bridge St. front with masonite-covered bays and paired upper
  windows under a bracketed cornice.
- `README.md`, `sculpt.py` (two-story block 24.0 m, eave 7.6 m, sloped
  roof to 8.2 m; one-story block 20.2 m, walls 4.7 m, gable 6.6 m,
  parapet only to 5.9 m; warehouse mass 4.1 m south; single brown
  brick-pattern texture for both sections), and `render.png` viewed
  against the photos.

## Identity / footprint

Identity confirmed via the nomination itself: Hugus's building "presently
known as Shively Hardware", matching the named Overture candidate
"Shivey Hardware Company" (spelling variant) at the Bridge/River corner,
point-in-footprint, 1123.1 m2, L-shaped 44.4 x 36.7 m outline. The
outline also takes in the mechanics shop and warehouses south of the
historic pair.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 2.5 |
| Openings/bays | 2.5 |
| Features | 2.5 |
| Materials/color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.4** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Frontage proportions and false front: the render stretches both historic
sections along a uniform ~44 m brown frontage, the one-story parapet
(5.9 m, below its 6.6 m gable) reads as a low band instead of the tall
false front dominating the photos, the two-story upper windows render
tiny, and its storefront is fully glazed where the photos show
masonite-covered bays. The warehouse mass inside the too-big footprint
barely reads, so the historic pair absorbs the whole outline.

## Fixes, in order

1. Raise the one-story false-front parapet well above the storefront
   toward the photo height (sign band on it), keeping the gable behind
   it subordinate; enlarge its bracketed corrugated overhang.
2. Rebalance the Bridge St. frontage between the two sections and the
   later attachments so neither historic block is stretched to fill the
   44 m outline; keep warehouse/mechanics mass low, plain and distinct.
3. Enlarge the paired 1/1 upper windows (east pair larger), cover the
   documented masonite bays instead of glazing them, and strengthen the
   dentil/bracket/bull's-eye cornice.
4. Separate materials: painted clapboard on the one-story section versus
   metal brick-look siding on the two-story section, instead of one
   brown brick texture throughout.

---

# Independent stage-5 re-judge — 84003656 Hugus Hardware

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-5.gltf` (sha256
`e3813f7b9683b96f0b7685fd3626a0ba63ae7fcb9840d2d37b1cb3e01708f472` for both;
stage-3 was `4a9e893f…`, so the fix round is a real geometry change).

## Evidence viewed

- Nomination Section 7, continuation sheet and photos from the local NPS
  cache (`84003656.txt`, `84003656-sheet.jpg`, Feb 1984): two attached-row
  buildings — one-story 1888 frame mercantile with tall false front/wood
  parapet, corrugated gable, painted clapboard, six-pane storefront,
  recessed double doors/transom, large bracketed corrugated overhang;
  two-story 1889/1899 building with iron pilasters, display windows,
  masonite-covered bays, metal brick-look siding, paired 1/1 upper windows
  (east pair larger), dentil/bracket/bull's-eye cornice. Mechanics shop and
  warehouses sit south inside the footprint.
- `README.md` stage-5 notes and `render.png` against the photos: parapet
  raised to 7.4 m with sign band, gable subordinated, overhang enlarged,
  frontage rebalanced (two-story 18 m / one-story 14 m / low attachment),
  upper windows enlarged, masonite bays covered, cornice strengthened,
  clapboard separated from brick-look siding.

## Identity / footprint

Identity confirmed via the nomination itself: Hugus's building "presently
known as Shively Hardware", matching the named Overture candidate "Shivey
Hardware Company" (spelling variant) at the Bridge/River corner,
point-in-footprint, 1123.1 m2, L-shaped 44.4 x 36.7 m outline also taking
in the mechanics shop and warehouses.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 2.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.8** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

The false front still does not dominate: in the photos the tall clapboard
parapet with its sign is the tallest, darkest element on the corner, while
in the render it is a low cream band with a dotted sign strip, visually
subordinate to the brown two-story block and its cream masonite panels,
which now over-dominate the ground floor. The warehouse/mechanics mass
behind remains indistinct, so the historic pair still absorbs most of the
too-big outline.

## Regression check

Stage 3 -> 5 compared: no structural regression — frontage rebalancing,
covered masonite bays, enlarged paired windows and the raised parapet are
all gains, and the paired windows stay regular. Two detail slips: the sign
band reads as a row of dots rather than lettering panel, and the material
split, while now present, inverts the photo values (cream one-story /
dark-brown two-story against light clapboard and light metal siding in the
photos). That colour inversion is why materials stays below the bar.
