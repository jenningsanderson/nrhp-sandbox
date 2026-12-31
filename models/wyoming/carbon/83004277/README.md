---
nrhp_ref: '83004277'
name: Hanna Community Hall
state: wyoming
county: Carbon
city: Hanna
address: Front St.
gers_id: a27a0de3-4c2e-4040-854b-e385417de48a
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: named candidate a27a0de3 "Hanna Basin Museum" (0.5 m from NRHP
  point, 222.2 m2, OpenStreetMap, score 39.5) stepped-rear outline 17.1 m wide, west
  depth 12.4 m / east depth 13.9 m, tracking the documented two-rectangle plan with
  west rectangle shorter in rear
lon: -106.5646474
lat: 41.8691022
eave_height_m: 3.5
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004277
sculpt: sculpt.py
anchor:
  lon: -106.5646474
  lat: 41.8691022
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000070000007773a72a23a45ac0f74bd5873fef4440cf9ecbd424a45ac0742502d53fef44405238cce124a45ac0f9fb20263cef4440d781188d21a45ac0f9fb20263cef444054e8178021a45ac01bacee4740ef44407773a72a23a45ac0384fd08140ef44407773a72a23a45ac0f74bd5873fef4440
  bbox:
  - -106.5647511
  - 41.8690231
  - -106.5645447
  - 41.8691561
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004277 - Hanna Community Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; `rounds/stage-1..3.gltf` retained untouched and still reproduced by `build(1..3)`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az 45) and visually compared with the nomination photos. No generic generator, no photo textures (clapboard texture carries wall colour), no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 PENDING RE-JUDGE** (stage-3 judge HELD 3.10, footprint none), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (front looking north x2, rear and west side looking southeast). Single-story white clapboard hall (1895, Linden Hall) consisting of two rectangles with the west rectangle shorter in the rear; south, west and east sides covered by a hipped asphalt-shingled roof with double gables in the rear; two chimneys on the east side, another at the top of the western hip; main (south) entrance covered by a bracketed gabled overdoor containing a semicircular arch; randomly spaced rectangular double-hung 8/8 and 6/6 windows; COMMUNITY HALL lettering on the front.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[83004277] top candidate a27a0de3-4c2e-4040-854b-e385417de48a v1 named "Hanna Basin Museum" (OpenStreetMap, 0.5 m from NRHP point, 222.2 m2, score 39.5); the stepped-rear outline (17.1 m wide; west depth 12.4 m, east depth 13.9 m) matches the documented two-rectangle plan. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: west and east rectangles (west shorter in rear), hip-front/gable-rear roof per rectangle, gabled entrance overdoor. 2 Openings/features: front windows/door with semicircular arch, east/west/rear windows, rear door and attic gable windows, overdoor posts and steps, three brick chimneys. 3 Materials: foundation/eave bands, corner boards, COMMUNITY HALL sign board (lettering abstracted), overdoor brackets.

5 Judge fix (stage 4 = independent judge, HELD 3.10): walls whitened to near-white with geometric horizontal clapboard coursing lines on every exterior face; squarer sash with pale frames and muntin grids (front 8/8, sides/rear 6/6; three windows west of the door, two east) and charcoal glass instead of dark-red; post-supported portico/steps replaced by the small wall-hugging bracketed gabled overdoor with semicircular arch in its gable and diagonal brackets, pale paneled door with round window; chimneys slimmed to tall slender brick-red stacks (two east, one at the western hip); legible hand-stroked COMMUNITY HALL lettering on the front wall east of the entrance. Render (SE, front + east side) viewed against the photos: coursed white hall, lettering, arched hood and slim brick chimneys now read (south/east faces still shade grey in the flat renderer).

## Palette / heights

Stage 5: near-white clapboard walls (clapboard texture carries the colour) with pale-grey coursing/frames (trim post-edited in `sculpt.py`), charcoal asphalt-shingle roof/glass/lettering, brick-red chimneys. Heights estimated from photos: eave 3.5 m, ridge 6.1 m, chimneys 7.1 m.

## Gaps / unmodelled complex members

Single-building listing; nothing else to model. Window placement is photo-guided but Section 7 calls it random, so exact spacing is approximate; lettering is hand-stroked block capitals, not the painted original; highway bridge in rear photo is not part of the listing. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Independent stage-3 judge — 83004277 Hanna Community Hall

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`a22c620e808aad7ef19b40383c78456332e0f033ccf007f8c909beb535f84dc5`).

## Evidence viewed

- Nomination Section 7 in cache `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/83004277.txt`
  (Text/Photos PDFs alongside): single-story white clapboard hall
  (1895, Linden Hall) of two rectangles, west rectangle shorter in the
  rear; south/west/east sides under a hipped asphalt-shingled roof with
  double gables in the rear; two chimneys on the east side, another at
  the top of the western hip; main entrance covered by a bracketed
  gabled overdoor containing a semicircular arch; randomly spaced
  rectangular double-hung 8/8 and 6/6 windows.
- Nomination photos `83004277-sheet.jpg` (front looking north x2; rear
  and west side looking southeast): bright white horizontal clapboard,
  squarish multi-pane windows with pale frames, small wall-hugging
  arched entrance hood, COMMUNITY HALL lettering on the front wall,
  tall slender brick chimneys, rear double gables with a rear door.
- `README.md`, `sculpt.py` (named 222.2 m2 stepped-rear footprint,
  17.1 m wide, west depth 12.4 m / east 13.9 m; eave 3.5 m, ridge
  6.1 m, chimneys 7.0 m) and `render.png` (SE view) against the photos.

## Identity / footprint

Identity: sound. Named "Hanna Basin Museum" candidate 0.5 m from the
NRHP point, and the stepped-rear outline tracks the documented
two-rectangle plan with the west rectangle shorter in the rear.
Single-building listing.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 2.5 |
| Materials/color | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.1** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Colour/materials: the documented white clapboard hall renders flat
mid-grey with dark-red windows and oversized near-black chimneys, so at
a glance it does not read as the white hall in every photo. The entrance
is also wrong in kind — a post-supported pedimented portico with steps
instead of the small bracketed gabled hood with semicircular arch tight
to the wall — and the COMMUNITY HALL lettering is not legible in the
render.

## Fixes, in order

1. Whiten the walls with visible horizontal clapboard coursing; pale
   window frames with 8/8 and 6/6 muntin grids and squarer proportions
   per the front photos (three windows west of the door, two east).
2. Replace the portico with the wall-hugging bracketed gabled overdoor
   and its semicircular arch; drop the freestanding posts/steps.
3. Slim the chimneys to the photos' tall slender brick stacks (two
   east, one at the western hip) in brick red, not near-black.
4. Add legible COMMUNITY HALL lettering on the front wall east of the
   entrance, as photographed.

---

# Independent stage-5 re-judge — 83004277 Hanna Community Hall

Re-judge did not sculpt this model. Completeness audit (fix worker
errored after writing stage-5 files): complete — `candidate.gltf`
byte-identical to `rounds/stage-5.gltf` (cmp clean; sha256
`66b07ae4943201dfc03f8a33344cf27ddcbe8f059e65ff1131a4147540d7712e`),
README stage-5 section present (Stages ¶5, Stage-5 palette,
status `stage-5-pending-rejudge`), `render.png` present and newer
than the candidate. Judged on that basis.

## Evidence viewed

- Stage-3 judge above (HELD 3.10, footprint `none`) and its fixes.
- Nomination Section 7 / photos in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/`
  (`83004277.txt`, `83004277-sheet.jpg`): single-story white
  clapboard hall of two rectangles (west shorter in rear), hipped
  asphalt roof with rear double gables, two east chimneys plus one
  at the western hip, bracketed gabled overdoor with semicircular
  arch, 8/8 and 6/6 double-hung windows, COMMUNITY HALL lettering.
- Stage-5 `README.md`, `sculpt.py` stage-5 markers, and `render.png`
  (SE view) against the photos.

## Identity / footprint

Identity: sound, unchanged. Named "Hanna Basin Museum" candidate
0.5 m from the NRHP point; stepped-rear outline tracks the
documented two-rectangle plan. Single-building listing.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.60** |

Verdict: **PUBLISHABLE** (bar: mean >= 3.5, no category < 3,
footprint >= 3; under ship-everything it ships either way — here it
clears the bar on merit).

## Largest discrepancy

All four stage-3 fixes landed: near-white walls with geometric
clapboard coursing, squarer pale-framed sash with muntin grids
(three windows west of the door, two east), wall-hugging bracketed
gabled overdoor with semicircular arch replacing the portico, slim
brick-red chimneys, and legible COMMUNITY HALL lettering east of the
entrance. Remaining gap is renderer shading: the south/east faces
still shade mid-grey rather than the photos' bright white, and the
lettering is hand-stroked block capitals, not the painted original.

## Regression check

No regression: stage-5 bounds 17.8 x 7.1 x 15.06 m vs stage-3
17.8 x 7.0 x 15.93 m (depth shrink is the intended portico/steps
removal), vertex count up (17,424 vs 6,180 VEC3) from coursing,
muntins and lettering; massing, rear double gables and chimney
count/placement retained.
