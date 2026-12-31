---
nrhp_ref: '84003635'
name: Divide Sheep Camp
state: wyoming
county: Carbon
city: Baggs
address: NE of Baggs
gers_id: ddd770cf-5a37-48ac-8761-03862ff1168b
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: only candidate ddd770cf (Microsoft ML, 3.5 m from NRHP point,
  83.0 m2, height 3.41 m, score 36.5) rectangle 10.0x8.2 m assigned to main cabin
  by size vs documented 25x40 ft (7.6x12.2 m) incl. screened porch and NE-SW long
  axis vs bunkhouse east-end door; identity provisional, ML outline wider/shorter
  than documented cabin; complex-partial, bunkhouse/spring house/generator shed unmodelled
lon: -107.289228
lat: 41.1150898
eave_height_m: 2.9
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003635
sculpt: sculpt.py
anchor:
  lon: -107.289228
  lat: 41.1150898
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 4
  wkb: 010300000001000000050000004ddc2a8881d25ac047b071fdbb8e44404ca8e0f082d25ac0c39d0b23bd8e4440e6ae25e483d25ac07768588cba8e4440e7e26f7b82d25ac02aff5a5eb98e44404ddc2a8881d25ac047b071fdbb8e4440
  bbox:
  - -107.2893
  - 41.115032
  - -107.289156
  - 41.115147
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003635 - Divide Sheep Camp

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; `rounds/stage-1..3.gltf` retained untouched and still reproduced by `build(1..3)`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az 75, matching the Main Cabin photo viewpoint) and visually compared with the nomination photos. No generic generator, no photo textures (clapboard texture carries log colour), no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 PENDING RE-JUDGE** (stage-3 judge HELD 2.70, one-of-several, identity provisional), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and site plan read, photos viewed (Main Cabin 1924, Bunkhouse 1914, Springhouse, Generator Shed). Main cabin: one-story corner-notched round-log structure with finished attic, hand-hewn inside, about 25x40 ft including a frame screened-in front porch, portland-cement concrete foundation at the south end and rock supports at the north end, unusual multi-paned handmade horizontal sliding windows; photo shows a steep-gabled south block with herringbone attic gable and two small windows, a lower north wing, and the screened porch at the far end. Bunkhouse is a rectangular corner-notched aspen-log structure with its one door at the east end; other structures are a 9-ft-square log spring house and a roughly 4x8 ft generator shed, grouped in a 100x275 ft fenced tract.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[84003635] has a single candidate, ddd770cf-5a37-48ac-8761-03862ff1168b v4 (Microsoft ML Buildings, 3.5 m from NRHP point, 83.0 m2, height 3.41 m, score 36.5), a 10.0x8.2 m rectangle with NE-SW long axis. Assigned to the main cabin: its area/orientation converge with the documented 25x40 ft cabin incl. porch (7.6x12.2 m, south/north ends) far better than the bunkhouse (east-end door implies E-W axis), the 9-ft spring house or the 4x8 ft generator shed -- but the ML outline is wider and shorter than the documented cabin, so identity is provisional. footprintProblem: `one-of-several` (complex-partial). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: steep-gabled south log block, lower north wing, screened front porch at the north end. 2 Openings/features: wide horizontal sliding windows, attic gable windows, doors, porch posts, stovepipe, steps. 3 Materials: concrete foundation band (south), rock supports (north), corner-notch log ends, eave trim, porch screen framing.

5 Judge fix (stage 4 = independent judge, HELD 2.70): geometric round-log coursing with dark chink/shadow lines on the south block and north wing, corner-notch log ends aligned to the courses alternating direction, black corner posts removed, weathered grey-brown log colour; side windows shrunk to small squarish multi-pane horizontal sliders, small attic-gable windows with herringbone chevron gable siding on the south block; plan stretched toward the documented 25x40 ft proportions (10.7 m long x 7.3 m wide, vs ML footprint 10.0x8.2 m and documented 12.2x7.6 m incl. porch) within/against the ML footprint, FOOTPRINTS/anchor unchanged and cabin-vs-bunkhouse assignment re-checked against the site plan/photos (still provisional -- see gaps); screened porch rebuilt as open screen framing (posts, rails, fine mullions, no solid walls). Render (az 75, south gable + east side + porch) viewed against the Main Cabin photo: log coursing/notches, herringbone gable, small sliders and screen framing now read.

## Palette / heights

Stage 5: weathered grey-brown round-log walls (clapboard texture carries the log colour) with dark-brown chink lines, grey-brown roof, concrete/screen grey-brown trim (post-edited in `sculpt.py`). Heights estimated from photo/footprint height 3.41 m: eave 2.9 m, steep ridge 5.7 m, stovepipe 6.3 m.

## Gaps / unmodelled complex members

COMPLEX PARTIAL: bunkhouse, spring house and generator shed (remaining contributing buildings/structure) NOT modelled -- only the matched main-cabin footprint is sculpted, that assignment is provisional (see match decision), and the `one-of-several`/provisional labels are kept prominent (judge fix 4 alternative; no footprints/anchors exist for the other structures in this record). Herringbone attic-gable siding and handmade window muntins abstracted; porch position at the north end inferred from the photo. No Mapillary (remote site); NPS photos were sufficient for the cabin.

## Judge reviews

# Independent stage-3 judge — 84003635 Divide Sheep Camp

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`c6f37ec35e738ee67bcbcb2e3682ca549113e63376087264da99acc71d7dd154`).

## Evidence viewed

- Nomination Section 7 in cache `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003635.txt`
  (Text/Photos PDFs and site plan alongside): main cabin one-story
  corner-notched round-log structure with finished attic, hand-hewn
  inside, about 25x40 ft (7.6x12.2 m) including a frame screened-in
  front porch, portland-cement concrete foundation at the south end and
  rock supports at the north end, unusual multi-paned handmade
  horizontal sliding windows; bunkhouse rectangular corner-notched
  aspen-log with its one door at the east end; 9-ft-square log spring
  house and roughly 4x8 ft generator shed in a 100x275 ft fenced tract.
- Nomination photos `84003635-sheet.jpg` (Main Cabin 1924, Bunkhouse
  1914, Springhouse, Generator Shed): steep-gabled south log block with
  patterned (herringbone) attic gable and small attic windows, strongly
  legible horizontal round-log coursing with corner notching, lower
  north wing, screened porch at the far end, small squarish side
  windows.
- `README.md`, `sculpt.py` (only candidate, Microsoft ML, 83.0 m2,
  10.0x8.2 m NE-SW rectangle assigned to the main cabin, identity
  provisional; eave 2.9 m, ridge 5.7 m, stovepipe 6.3 m; bunkhouse/
  spring house/generator shed unmodelled) and `render.png` (SE view)
  against the Main Cabin photo.

## Identity / footprint

Identity: provisional, as the README honestly states. The single ML
rectangle is assigned to the main cabin by elimination (too big for the
spring house/generator shed; NE-SW long axis vs the bunkhouse's
east-end door), but it is wider and shorter than the documented cabin
(10.0x8.2 m, aspect ~1.2, vs 12.2x7.6 m incl. porch, aspect ~1.6), so
the model is squatter than the cabin and the assignment cannot be
confirmed from the footprint alone. One member of a four-structure
complex; the rest are unmodelled.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 2.5 |
| Features | 2.5 |
| Materials/color | 2.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.7** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled,
with the provisional identity kept explicit).

## Largest discrepancy

Log construction is not legible: walls render as smooth uniform dark
brown with black corner posts, where the photo's defining feature is
round-log coursing with corner notching. The side windows are also
overscaled into long multi-pane glass bands, against the photo's small
squarish windows and the text's handmade horizontal sliders, and the
herringbone attic gable is absent.

## Fixes, in order

1. Give walls visible round-log coursing with chink/shadow lines and
   corner-notch log ends aligned to courses; remove the black corner
   posts; weathered grey-brown log colour.
2. Shrink side windows to the photo's small squarish multi-pane
   horizontal sliders; small attic-gable windows with herringbone
   gable siding on the south block.
3. Stretch the plan toward the documented 25x40 ft proportions within/
   against the ML footprint and re-check the cabin-vs-bunkhouse
   assignment against the site plan before treating identity as settled.
4. Model the bunkhouse, spring house and generator shed (or keep the
   one-of-several/provisional labels prominent in the shipped record);
   make the screened porch read as screen framing, not solid wall.

---

# Independent stage-5 re-judge — 84003635 Divide Sheep Camp

Re-judge did not sculpt this model. Completeness audit (fix worker
errored after writing stage-5 files): complete — `candidate.gltf`
byte-identical to `rounds/stage-5.gltf` (cmp clean; sha256
`91c28bcc8167977680ede6976f10fbc39c306d8ea59362932e4ad6d843affe7a`),
README stage-5 section present (Stages ¶5, Stage-5 palette,
status `stage-5-pending-rejudge`), `render.png` present and newer
than the candidate. Judged on that basis.

## Evidence viewed

- Stage-3 judge above (HELD 2.70, `one-of-several`, identity
  provisional) and its fixes.
- Nomination Section 7 / photos in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/`
  (`84003635.txt`, `84003635-sheet.jpg`): main cabin one-story
  corner-notched round-log, ~25x40 ft incl. frame screened porch,
  steep-gabled south block with herringbone attic gable, lower
  north wing, small squarish handmade horizontal sliders; bunkhouse,
  spring house and generator shed complete the complex.
- Stage-5 `README.md`, `sculpt.py` stage-5 markers, and `render.png`
  (az 75, south gable + east side + porch) against the Main Cabin
  photo.

## Identity / footprint

Identity: still provisional, honestly labelled. The single ML
rectangle (83.0 m2, 3.5 m from NRHP point) remains assigned to the
main cabin by elimination; stage 5 stretches the plan toward the
documented 25x40 ft proportions (10.7 x 7.3 m) within/against the
ML footprint with anchor unchanged, which improves proportions but
cannot confirm the cabin-vs-bunkhouse assignment. One member of a
four-structure complex; the rest remain unmodelled.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.30** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
footprint fit below bar on the provisional ML assignment; under
ship-everything this HELD model still ships, honestly labelled,
with the provisional identity and `one-of-several` kept explicit).

## Largest discrepancy

The model-side fixes landed — geometric round-log coursing with
chink lines and corner-notch log ends, black corner posts gone,
weathered grey-brown logs, small squarish multi-pane sliders,
herringbone attic gable, screened porch as open screen framing —
so the remaining discrepancy is the footprint itself: a provisional
ML outline wider/shorter than the documented cabin, stretched
against its own footprint, with three of four complex members
absent. Log coursing also reads more regular/mechanical than the
photo's hand-hewn rounds.

## Regression check

No regression: stage-5 bounds 12.24 x 6.3 x 13.68 m vs stage-3
12.29 x 6.3 x 13.29 m, vertex count up (13,464 vs 6,252 VEC3) from
coursing/notches/screen framing; south-block/north-wing/porch
massing retained, overscaled glass bands and black corner posts
removed as intended.
