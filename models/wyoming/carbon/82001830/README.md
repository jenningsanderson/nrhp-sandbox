---
nrhp_ref: '82001830'
name: Jim Baker Cabin
state: wyoming
county: Carbon
city: Savery
address: Off WY 70
gers_id: 03608c41-d8b6-48aa-9a9d-7c480506adf6
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: 'named candidate Jim Baker Cabin 35.0m, 163.4 m2 T-shaped bbox
  11.6x17.4 m vs documented lower 4.88x9.45 m (46 m2), ~3.5x cabin area presumably
  including museum/adjacent structure: footprint too-big (NOT wrong-building -- judge
  identity correction: nomination continuation sheet states cabin formerly in Frontier
  Park, Cheyenne "is now located at Savery, Wyoming, not far from its original location",
  moved 1973, reassembled at Savery on school-district property as a museum, most
  logs original; the Savery cabin IS the historic cabin, returned); documented form
  modelled in north bar of T (u -4.7..4.7, v -0.5..4.4), which portion of the T is
  the cabin itself unverified from cache evidence'
lon: -107.4494676
lat: 41.0264492
eave_height_m: 2.92
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001830
sculpt: sculpt.py
anchor:
  lon: -107.4494676
  lat: 41.0264492
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000009000000cc1cdce7c2dc5ac0c027316365834440363d2828c5dc5ac03da5396865834440bfdb172bc5dc5ac0b052e68b62834440a70f13c3c4dc5ac01b930f8b62834440664e97c5c4dc5ac075b6364360834440f553d279c3dc5ac0b777b2406083444037154e77c3dc5ac0b052e68b628344408a5b60eac2dc5ac01b930f8b62834440cc1cdce7c2dc5ac0c027316365834440
  bbox:
  - -107.4495342
  - 41.0263749
  - -107.4493961
  - 41.0265322
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001830 - Jim Baker Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 2.80, footprintProblem `too-big` — corrected from `wrong-building`, see below), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed. Weatherbeaten two-story rough-hewn cottonwood log fort-house, logs 12-15 in, concrete foundation. Lower story 16x31 ft exterior, two rooms, two windows each on north and south walls, door on each east and west face. Smaller second story single room approx 15 ft square, window on north and south, doors at east and west ends opening onto slightly sloping first-story roof. Cupola removed 1881, not modelled. Identity correction (judge): nomination continuation sheet states the cabin, formerly in Frontier Park, Cheyenne, "is now located at Savery, Wyoming, not far from its original location", moved 1973, reassembled at Savery on school-district property as a museum, most logs original — the Savery cabin IS the historic cabin, returned, not a replica; 1980 photos caption Savery. Photos: historic view with railing, NW, east, west facade Savery 1980, north+east Savery.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[82001830] candidate 03608c41-d8b6-48aa-9a9d-7c480506adf6 v1 (163.4 m2, score 23.3, dist 35.0 m, name 'Jim Baker Cabin'): named candidate Jim Baker Cabin 35.0m, 163.4 m2 T-shaped bbox 11.6x17.4 m vs documented lower 4.88x9.45 m (46 m2), ~3.5x cabin area presumably including museum/adjacent structure. footprintProblem: `too-big` (corrected from `wrong-building` per judge identity correction above — Savery IS the historic cabin, moved back 1973). Documented form modelled in the north bar of the T (u -4.7..4.7, v -0.5..4.4); which portion of the T-shaped footprint the cabin itself occupies is unverified from cache evidence, so it will not fill the footprint on the map. Anchor is the footprint ring vertex-mean, unverified.

## Stages

5 (judge fix): record corrected `wrong-building` -> `too-big` with Savery-return evidence quoted above; visible horizontal log coursing (chink lines every ~0.34 m, 12-15 in courses) on both stories with course-aligned alternating corner log ends; plain plank doors with vertical grooves/ledge brace (no transom panes, no black fill); smaller multi-pane windows; concrete-grey foundation without cream band; roof-deck railing around exposed lower roof at BOTH ends (east and west decks, north/south edges); upper hip flattened toward near-flat overhanging roof. FOOTPRINTS/anchor unchanged; cabin portion of T footprint still unverified (see match).

1 documented 9.4x4.9 m lower log block, sloping lower roof deck, 4.6 m square upper story offset west, shallow hip roof. 2 east/west doors both levels, two lower + one upper windows north and south. 3 log-end protrusions at corners, foundation band, east roof-deck rail. Render viewed against the nomination photos; texture carries the wall colour.

## Palette / heights

Wall [0.59, 0.51, 0.42, 1] weatherbeaten grey-brown (clapboard texture carries wall colour), roof/foundation [0.43, 0.4, 0.37, 1] concrete grey, accent [0.18, 0.15, 0.12, 1]. Heights (stage 5): eave 2.92 m, total 6.0 m, estimated from nomination dimensions/photos where not documented.

## Gaps / unmodelled complex members

Savery cabin is the historic cabin returned in 1973 (see identity correction); which portion of the too-big T-shaped footprint it occupies is unverified. Cupola removed 1881 not modelled; upper-story offset inferred from photos. No Mapillary needed; NPS photos were sufficient for form (identity caveats above are footprint/record issues, not form).

## Judge reviews

# Independent stage-3 judge — 82001830 Jim Baker Cabin

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`b752c3e6eaaf13bbcc7276922a00b80432c1816cf805c18c4a98efa180a66f15`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/82001830.txt`
  (Text/Photos PDFs alongside): weatherbeaten two-story rough-hewn
  cottonwood log fort-house, logs 12-15 in, concrete foundation; lower
  story 16 x 31 ft, two rooms, windows on the long walls, a door on each
  short end; smaller second story approx. 15 ft square, one window on each
  long wall, doors at both ends opening onto the slightly sloping
  first-story roof; cupola removed 1881 (correctly not modelled); early
  railing at the base of the second story.
- Identity evidence in the same text: the later continuation sheet states
  the cabin, formerly in Frontier Park, Cheyenne, "is now located at
  Savery, Wyoming, not far from its original location", moved 1973,
  reassembled at Savery on school-district property as a museum, most logs
  original. The README's "presumably replica/museum cabin
  (wrong-building)" reading is therefore not supported — the Savery cabin
  is the historic cabin, returned.
- Nomination photos `82001830-sheet.jpg` (historic view with railing; NW;
  east; Savery 1980 west facade and north+east faces): strongly horizontal
  log coursing with protruding corner log ends, near-flat upper roof with
  overhang, roof-deck railing, plain plank doors, small multi-pane windows.
- `README.md`, `sculpt.py` (documented 9.4 x 4.9 m lower block, 4.6 m
  square upper story offset west, shallow hip, doors both levels both
  ends, two lower + one upper windows per long wall, log-end blocks,
  foundation band, east rail only), and `render.png` viewed against the
  photos.

## Identity / footprint

Identity: the named Savery footprint is the returned historic cabin (see
above), so this is not a wrong-building match. But the footprint itself is
far larger than the cabin: named candidate 35.0 m, 163.4 m2, T-shaped bbox
11.6 x 17.4 m vs documented lower story 4.88 x 9.45 m (46 m2) — roughly
3.5x the cabin's area, presumably including museum/adjacent structure.
The documented form is modelled centred in that footprint and will not
fill it on the map.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 2.5 |
| Materials/color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.8** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Log construction is not legible: walls render as smooth uniform brown
(clapboard texture not visible) with only corner log-end blocks, where the
photos' defining feature is rough-hewn horizontal log coursing with
chinking. The cream foundation band and black doors with transom panes
are invented details; the roof-deck railing exists on one end only.

## Fixes, in order

1. Correct the record: footprintProblem `wrong-building` -> `too-big`,
   with the Savery-return evidence quoted; verify what the T-shaped
   footprint actually covers and re-centre/re-orient the cabin on the
   cabin portion only.
2. Give walls visible horizontal log coursing (12-15 in courses, chink
   lines, weatherbeaten grey-brown variation) on both stories; keep
   corner log ends aligned with courses.
3. Plain plank doors (no transom panes, no black fill); smaller
   multi-pane windows per photos; concrete-grey foundation without the
   cream band.
4. Roof-deck railing around the exposed lower roof at both ends per the
   historic photo; flatten the upper hip toward the near-flat overhanging
   roof in the 1980 photos.

---

# Independent re-judge stage 5 — 82001830 Jim Baker Cabin

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (sha256
`52ed5bb6c6d9c76013b266043977e5f539eb226cd77633a6ff764e8b0391553e` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged.

## Evidence viewed

- Nomination text/photos from the shared Wyoming NPS cache
  (`82001830.txt`, `82001830-sheet.jpg`): weatherbeaten two-story
  rough-hewn cottonwood log fort-house, 12-15 in logs, concrete
  foundation; lower story 16 x 31 ft with two windows per long wall and a
  door on each short end; smaller approx. 15 ft square second story with
  one window per long wall and end doors onto the slightly sloping
  first-story roof; cupola removed 1881, correctly not modelled; historic
  railing at the roof deck. Photos: historic view with railing, NW, east,
  Savery 1980 west facade and north+east faces.
- Identity evidence in the same text: the continuation sheet states the
  cabin, formerly in Frontier Park, Cheyenne, "is now located at Savery,
  Wyoming, not far from its original location", moved 1973 and reassembled
  at Savery as a museum with most logs original — the Savery cabin IS the
  historic cabin, returned, not a replica. Stage-5 README now records this
  correction.
- Stage-5 `README.md` and `render.png` against the photos: visible
  horizontal log coursing with chink lines on both stories and
  course-aligned corner log ends, plain plank doors (no transom panes, no
  black fill), smaller multi-pane windows, concrete-grey foundation
  without the cream band, roof-deck railing at both ends, upper hip
  flattened toward the near-flat overhanging roof.

## Identity / footprint

Identity confirmed as the returned historic cabin at Savery (above), so
this is not a wrong-building match. The footprint itself remains far
larger than the cabin: named candidate 35.0 m, 163.4 m2, T-shaped bbox
11.6 x 17.4 m vs documented lower story 4.88 x 9.45 m (46 m2), roughly
3.5x the cabin area, presumably including museum/adjacent structure; the
documented form is modelled in the north bar of the T and which portion
of the T the cabin occupies is still unverified, so it will not fill the
footprint on the map.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **3.20** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).
Improved from stage-3 mean 2.80; footprint fit alone holds it below the
bar — the building form itself now passes every other category.

## Largest discrepancy

Footprint, not form: the too-big T-shaped footprint and unverified cabin
portion within it. On form, log coursing is now legible but reads more
regular and darker-lined than the rough-hewn weatherbeaten logs in the
photos, and the railing at the far (east) deck is much less legible than
at the near end.

## Regression check

Stage 3 -> 5: accessor bbox essentially unchanged (10.1 x 6.2 x 5.85 ->
10.16 x 5.96 x 6.06 m), height slightly lowered by the flattened hip;
invented cream foundation band and black transom doors removed, windows
stay regular multi-pane rectangles, railing extended to both ends, no
feature lost and no over-complication. No regression found.
