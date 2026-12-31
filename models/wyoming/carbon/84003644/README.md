---
nrhp_ref: '84003644'
name: First State Bank of Baggs
address: 10 S. Miles St., Baggs, Carbon County, Wyoming
listed: 1984-09
category: building
overture:
  gers_id: b2adc0fb-b33d-4d1e-9e06-cd6e8239e5c9
  version: 1
  release: 2026-12-16.0
anchor:
- -107.6594372
- 41.03594185
status: held
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
height:
  eave_m: 4.2
  total_m: 7.6
  note: 'Stage 5: eave 4.2 m, pediment peak 7.6 m, estimated from the photos against
    the 9.7 m footprint width; no documented height.'
materials:
  text_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003644.pdf
  photos_pdf: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003644.pdf
  cache: goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003644-Text.pdf
    and 84003644-Photos.pdf (fetched 2026-12-30, paced; Section 7 read, photos viewed)
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
---

# First State Bank of Baggs (84003644)

## Match

Top candidate `b2adc0fb-b33d-4d1e-9e06-cd6e8239e5c9` v1 named "First State Bank of Baggs" (OSM, 267.5 m2, score 49.9, name-similarity 1.00, 15.1 m from the NRHP point). Identity is firm by exact name; the 29.5x9.7 m rectangle also takes in the recent shed-roof additions on the south side and back, so the footprint is too big for the original 1907-08 bank alone and those additions are modelled low. Hence `footprint_problem: too-big`.

Sculpt origin is the footprint ring vertex-mean `[-107.6594372, 41.03594185]`, never the
NRHP locator point. Overture release 2026-12-16.0 via the Wyoming match
file `wyoming-matches.json` records[84003644].

## Evidence

- Section 7: "This one-story log structure has a gable roof, concrete foundation, and is covered with stumped [stamped] sheet metal. The front features an oversized pediment with brackets evenly spaced in the gable end overhang and beneath the end pent. The gable end also features a stylized pediment above the recessed entry. The porch is supported by four tin fluted columns with pedestals and capitols; the two outside end columns are square with ionic treatments while the two inside columns are round, tapered and feature doric treatments."
- Section 7: "The exterior wall of the building has five evenly spaced double hung one-over-one windows with plain surrounds... The wide front door is flanked by two oversized set-in windows with three narrow transoms evenly spaced above the door and windows. The building features a small shed roof addition on the side used for drive-in liquor sales, and another on the back. Both additions are recent."
- Photos (April 1984, view west at front and side; view west at front facade): white-painted stamped metal, dark roof, pediment wider than the block, four porch columns, sign lettering on the entablature (abstracted as a sign panel, lettering not modelled). Front faces east.

No Mapillary was used; the NPS nomination text and photos were sufficient.
No photo textures; the plain material texture carries the wall colour.

## Stages

- Stage 1: main gabled block offset north in the footprint, recessed porch under the oversized east pediment and entablature, low shed-roof additions south and at the rear.
- Stage 2: four porch columns (square Ionic outside, round Doric inside), recessed wide door flanked by oversized windows with three narrow transoms, five north-wall 1/1 windows, plainer south and addition openings.
- Stage 3: pediment brackets in the gable overhang and beneath the pent, stylized entry pediment, concrete foundation bands, corner pilasters, abstracted sign panel; stamped-metal ashlar-pattern texture carrying the white colour.

- Stage 5 (fix round): main block shortened to compact photo proportions (12.0 m), south/rear additions shrunk to small low sheds, pediment widened to 10.2 m and steepened to 7.6 m with large dark brackets in the overhang and beneath the pent, light sign panel on the entablature, walls brightened to white stamped metal (plain texture carries the colour, dark roof kept), recessed entry/oversized flanking windows/three transoms enlarged; five north 1/1 windows verified in a north-elevation render.
`sculpt.py` takes no arguments and writes `rounds/stage-1.gltf`,
`rounds/stage-2.gltf`, `rounds/stage-3.gltf`, `rounds/stage-5.gltf`
and `candidate.gltf`; candidate is a byte-identical copy of stage 5. Rendered with
`pipeline/manual/render_fit.py` to `render.png` and compared against the
nomination photos.

## Judge

Independent stage-3 judge: mean 2.50 HELD, footprint_problem too-big (see `JUDGE.md`, unedited). Stage 5 above addresses its fixes in order; candidate is stage 5, **pending re-judge**. Known uncertainties: original bank depth within the too-big rectangle, exact side-addition extent, sign lettering abstracted.

## Judge reviews

# Independent stage-3 judge — 84003644 First State Bank of Baggs

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`6dac80ce4599bbd7d838af0935abae99c2c821f344206a9789f2a85ef8fbd756`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/84003644.txt`
  (Text/Photos PDFs alongside): one-story log structure, gable roof,
  concrete foundation, stamped sheet metal; oversized front pediment with
  brackets in the gable overhang and beneath the end pent; stylized pediment
  over recessed entry; porch on four tin fluted columns (square Ionic
  outside, round tapered Doric inside); five evenly spaced 1/1 side windows;
  wide door flanked by oversized windows with three narrow transoms; small
  recent shed-roof additions on side and back. Nomination boundary includes
  only the original bank on the north part of the parcel.
- Nomination photos `84003644-sheet.jpg` (April 1984, view west at front
  and side; view west at front facade): compact white block, pediment
  clearly wider and taller than the block behind it, large dark brackets,
  sign lettering on the entablature, thick white columns, dark roof.
- `README.md`, `sculpt.py` (main block 17.0 x 7.4 m, eave 4.2 m, roof to
  6.9 m, pediment face 9.8 m wide to 7.2 m, south addition 12.0 m long,
  rear addition 8.6 m long, white wall colour with ashlar texture), and
  `render.png` viewed against the photos.

## Identity / footprint

Identity confirmed: named Overture candidate "First State Bank of Baggs",
name-similarity 1.00, 15.1 m from the NRHP point, 267.5 m2, 29.5 x 9.7 m
rectangle. The rectangle also takes in the recent south and rear shed
additions, so it is too big for the original bank alone; the model fills
it with a long main block plus full south/rear masses.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 2.5 |
| Openings/bays | 3.0 |
| Features | 2.5 |
| Materials/color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.5** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Length/massing: the render reads as a long gabled hall (17 m main block
plus 8.6 m rear mass inside the 29.5 m too-big rectangle) with a modest
pediment, whereas the photos show a compact bank dominated by an
oversized pediment wider than the block, with only small recent shed
additions. The 12 m south addition is far more prominent than the
documented "small" side addition, and the white stamped metal renders
mid-grey.

## Fixes, in order

1. Shorten the main bank block toward the compact photo proportions and
   shrink the south/rear additions to small low sheds; do not let the
   too-big footprint dictate the historic block's length.
2. Enlarge/steepen the pediment relative to the block, with larger dark
   brackets in the overhang and beneath the pent, and a light sign panel
   on the entablature instead of the dark accent strip.
3. Brighten walls/columns to the white painted stamped metal in the
   photos; keep the dark roof.
4. Make the recessed entry, oversized flanking windows and three transoms
   read at render scale; verify the five north 1/1 windows in a north
   elevation render.

---

# Independent stage-5 re-judge — 84003644 First State Bank of Baggs

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-5.gltf` (sha256
`f0fab805345c00c260f16cc7ddbab19fe3ad3f076d63c9b261ec56d35a8c677f` for both;
stage-3 was `6dac80ce…`, so the fix round is a real geometry change).

## Evidence viewed

- Nomination Section 7 and photos from the local NPS cache
  (`84003644.txt`, `84003644-sheet.jpg`, April 1984): one-story stamped-metal
  bank, oversized pediment wider/taller than the block with brackets in the
  gable overhang and beneath the pent, sign lettering on the entablature,
  four porch columns (square Ionic outside, round Doric inside), recessed
  wide door flanked by oversized windows with three transoms, five evenly
  spaced 1/1 side windows, small recent shed additions south and rear.
- `README.md` stage-5 notes and `render.png` against the photos: main block
  shortened to 12.0 m, additions shrunk to small low sheds, pediment widened
  to 10.2 m / 7.6 m with large dark brackets, walls brightened, entry and
  flanking windows enlarged, five north windows present in the render.

## Identity / footprint

Identity confirmed: named Overture candidate "First State Bank of Baggs",
name-similarity 1.00, 15.1 m from the NRHP point, 267.5 m2, 29.5 x 9.7 m
rectangle that also takes in the recent south/rear additions.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.0** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

The pediment still does not dominate as in the photos: it renders as a
mid-grey triangle on tan trim rather than the white, sign-lettered
entablature mass, and the dark main roof behind it still reads as a long
hall. The stage-5 shortening and enlarged brackets/entry are real gains,
but the sign panel does not read at render scale and the stylized entry
pediment is not visible.

## Regression check

Stage 3 -> 5 compared: no regression or over-complication. The five north
windows stay regular and evenly spaced, columns/openings were enlarged not
multiplied, and the additions shrank rather than accreting detail. The one
over-scaled element is the bracket blocks, which read as chunky black
studs rather than shaped brackets — a silhouette-detail error, not a
regression. Footprint fit remains capped by the too-big rectangle: the
model now deliberately underfills its length, which is the right call for
the historic block but still a compromised fit.
