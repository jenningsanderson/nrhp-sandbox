---
nrhp_ref: '86003233'
name: Elk Mountain Hotel
state: wyoming
county: Carbon
city: Elk Mountain
address: Bridge Street and County Road 402
gers_id: d2bf5752-4bb9-4e7e-a335-b639fa87ad06
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: named candidate d2bf5752 'Elk Mountain Hotel' (74.9 m from NRHP
  point, 484.7 m2, polygon-overlap 0.51, name-sim 1.00); outline merges main block
  with rear hipped/shed extensions, 36 m long
lon: -106.4125368
lat: 41.6875472
eave_height_m: 6.9
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003233
sculpt: sculpt.py
anchor:
  lon: -106.4125368
  lat: 41.6875472
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000900000095850a69689a5ac0570b47eb03d84440acdb453d699a5ac010bba58b03d84440d704076a679a5ac02c7de882fad74440fc879922659a5ac026ba7889fbd744406c825e6e669a5ac017c6ccf401d84440f66ba11a659a5ac07cb94f8e02d844403d1867c2659a5ac07adbf1cb05d8444077555689689a5ac063fb7f8b04d8444095850a69689a5ac0570b47eb03d84440
  bbox:
  - -106.4126733
  - 41.6873325
  - -106.4124209
  - 41.6876769
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003233 - Elk Mountain Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` retained as judged plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage-5 fix round), publishable false.

## Evidence (nomination Section 7 + continuation read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and continuation read, photos viewed (hotel front and east side looking west, east side looking SE, Garden Spot Pavilion exterior/interior). Two contributing buildings: the 1905 Elk Mountain Hotel and the Garden Spot Pavilion dance hall ~100 m NE (separate footprint, unmodelled). Hotel: two-story front-gabled wood-frame Folk Victorian, stone foundation, symmetrical 3-bay south facade with 1/1 sash flanking central doors on both stories, gable window with sidelights, full-facade two-tier porch with rough-hewn columns and turned-spindle balustrade, side elevations five bays deep, enclosed shed-roofed east entrance, stucco chimney on east elevation plus central chimney, hipped rear extension with hipped dormer and shed addition east/north, cedar shiplap covered 1948 with asbestos, being replaced with clapboard.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[86003233] top candidate d2bf5752-4bb9-4e7e-a335-b639fa87ad06 v2 named "Elk Mountain Hotel" (74.9 m, 484.7 m2, polygon-overlap 0.51, name-sim 1.00) -- identity firm by name; the second candidate cf49a6f0 to the NE is consistent with the Pavilion. The hotel outline merges the main block with its rear extensions (36 m overall, jogged east side), so footprintProblem: `too-big`; massing splits main block / rear extension inside the outline. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: front-gabled main block, two-tier porch decks/roof, rear hipped extension. 2 Openings/features: 3-bay south facade both stories, gable window, porch columns and spindle rails, five-bay sides, central gabled dormers, east enclosed entrance, chimneys, rear-extension windows. 3 Materials: stone foundation bands, eave trim, corner boards, gable sidelights, steps. Render (SE, front + east side) viewed against photos: two-tier porch, front gable and long east elevation with rear extension read; clapboard texture carries the pale siding colour.

## Palette / heights

Pale clapboard walls (clapboard texture), dark shingle roofs, pale trim/porch, dark glazing. Heights from photos: eave 6.9 m, ridge 10.1 m, chimney 10.4 m.

## Gaps / unmodelled complex members

Garden Spot Pavilion (second contributing building) not modelled -- separate footprint NE. Rear-extension split inside the merged outline is approximate; spindle balustrade simplified to rails/posts. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix round (pending re-judge)

Stage-3 judge: mean 2.90 HELD, footprintProblem `too-big` (merged
outline — anchor/footprint unchanged). Fixes applied in `sculpt.py`
(`build(5)`; stages 1-3 retained byte-identical), candidate =
`rounds/stage-5.gltf` (cmp-verified), render re-made (SE, front +
east side) and viewed against photos:

1. Main block narrowed 12 -> 10 m inside the outline, front gable
   steepened (ridge 10.1 -> 11.0 m over 6.9 m eave, chimney 11.3 m);
   two-tier porch deepened to 2.7 m with heavy square posts, pitched
   porch roof with fascia, and denser spindle balustrade.
2. Rear extension shrunk (17.2 -> 13.5 m wide) and lowered (eave
   5.4 -> 4.3 m, hip top 7.6 -> 6.0 m), stepping down from the main
   block; hipped dormer added on its east slope; large windows on
   rear north face and exposed east strip; lower shed addition
   distinguished east of it with its own shed roof and large east
   windows.
3. 3-bay facade, gable window + sidelights and five-bay sides kept;
   east enclosed entrance (now with door) and stucco chimney sit
   between the checked side bays.
4. Garden Spot Pavilion remains unmodelled and explicitly queued as
   the second contributing building on its own separate footprint NE;
   not merged into this model.

## Judge reviews

# Independent stage-3 judge — 86003233 Elk Mountain Hotel

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (md5 `1b4759ec8a4673f2d39a4505cc6010ac`; sha256
`59ef1cca78d977ea2f70151356112db809317b88cab86ad9c4bd55d604905c07`).

## Evidence viewed

- Nomination Section 7 + continuation in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/86003233.txt`
  (Text/Photos PDFs alongside): two contributing buildings — the 1905 hotel
  and the Garden Spot Pavilion dance hall ~100 m NE. Hotel: two-story
  front-gabled wood-frame Folk Victorian, stone foundation, symmetrical
  3-bay south facade with 1/1 sash flanking central doors on both stories,
  gable window with sidelights, full-facade two-tier porch with rough-hewn
  columns and turned-spindle balustrade, central gabled dormers on each roof
  side, side elevations five bays deep, enclosed shed-roofed east entrance,
  stucco chimney on east elevation plus central chimney, hipped rear
  extension with hipped dormer and shed addition east/north, cedar shiplap
  covered 1948 with asbestos, being replaced with clapboard.
- Nomination photos `86003233-sheet.jpg` (hotel front/east side looking west:
  steep front gable, deep two-tier porch, long east elevation stepping down
  to lower rear extensions; east side looking SE: dormer, east chimney,
  enclosed entrance, low wide rear extension with large windows; Pavilion
  exterior/interior).
- `README.md`, `sculpt.py` (main block 12 x 22 m, eave 6.9 m, ridge 10.1 m,
  two-tier porch decks/columns/rails, 3-bay facade, five-bay sides, dormers,
  east enclosed entrance, chimneys, rear hipped extension 17.2 x 10.6 m
  inside the merged outline) and `render.png` (front + east side) viewed
  against the photos.

## Identity / footprint

Identity confirmed by name: candidate `d2bf5752-4bb9-4e7e-a335-b639fa87ad06`
"Elk Mountain Hotel", 74.9 m from the NRHP point, 484.7 m2, polygon-overlap
0.51, name-sim 1.00; the NE candidate is consistent with the Pavilion, the
second contributing building, which is a separate footprint and unmodelled.
The hotel outline merges the main block with its rear hipped/shed extensions
(36 m overall, jogged east side), so the main/rear split inside it is
approximate and the rear mass is oversized relative to the photos.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 2.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.9** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Massing proportions: the main block is too wide and its front gable too
shallow (ridge 10.1 m over a 6.9 m eave across a 12 m width) against the
steep, narrow front gable in the photos, the two-tier porch reads as thin
flat slabs on spindly columns rather than the deep rough-hewn porch, and the
rear extension is a tall, wide hipped block (17.2 m wide, eave 5.4 m) where
the photos show a lower, stepping-down rear range; its east wall is largely
blank in the render where the east-side photo shows large windows.

## Fixes, in order

1. Narrow/steepen the main front gable toward photo pitch (raise ridge or
   narrow the block within the outline) and deepen the two-tier porch with
   heavier columns, a real porch roof pitch and denser spindle balustrade.
2. Shrink and lower the rear extension inside the merged outline, step it
   down from the main block as in the photos, add its hipped dormer and the
   large east/north windows, and distinguish the shed addition.
3. Keep the 3-bay facade, gable sidelights and five-bay sides, but check
   side-bay spacing against the east photo so the east chimney and enclosed
   entrance sit in the right bays.
4. Model or explicitly queue the Garden Spot Pavilion as the second
   contributing building on its own footprint; do not merge it into this one.

---

# Independent stage-5 re-judge — 86003233 Elk Mountain Hotel

Judge did not sculpt this model. Audit: `candidate.gltf` byte-identical to
`rounds/stage-5.gltf` (md5 `56cc28bf40e653f91a1e72f50b56ae3a`, sha256
`6b1d7c3d8cc68f43156e8108554da756d0bb1904d90a544226471cb297e8f876`, 282307 bytes);
stage-3 retained distinct (sha256 `59ef1cca…c07` as above).

## Evidence viewed
Nomination Section 7/continuation summary and photo sheet in Wyoming NPS
cache (`86003233-sheet.jpg`: front/east looking west — steep front gable,
deep two-tier porch, long east elevation stepping down; east side looking
SE — dormer, east chimney, enclosed entrance, low wide rear extension with
large windows; Garden Spot Pavilion exterior/interior), `README.md`
stage-5 fix notes, `sculpt.py` `build(5)`, and stage-5 `render.png`
(front + east side) compared with those photos. No new NPS fetch, no Overpass.

## Identity / footprint
Identity firm by name: `d2bf5752-4bb9-4e7e-a335-b639fa87ad06`
"Elk Mountain Hotel", 74.9 m, 484.7 m2, overlap 0.51, name-sim 1.00.
Outline still merges main block + rear hipped/shed extensions (36 m);
narrowing/shrinking inside it is an approximation, anchor unchanged.
Garden Spot Pavilion (second contributing building, separate footprint NE)
remains unmodelled/queued, correctly not merged.

footprintProblem: `too-big`

## Scores
| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.00** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
mean 3.00 and footprint 2.5 fail). Under ship-everything this HELD model
still ships, honestly labelled too-big / merged outline.

## Largest discrepancy
Proportions/footprint: main block is narrower and gable steeper
(10 m, ridge 11.0 m) and rear range lower/smaller with large windows and
hipped dormer, but the whole still reads long/heavy inside the merged
outline and walls render grey-taupe rather than the pale/white clapboard
in the photos; gable window does not read as the photo's cross/sidelight
feature and side dormer is small.

## Regression check (stage 3 -> 5)
No structural regression: 3-bay facade, gable sidelights, five-bay sides,
east entrance/chimney retained; porch deepened (2.7 m) with heavier posts,
pitched roof and denser spindles; rear extension stepped down and shed
addition distinguished. Materials score lowered on render colour vs photo
pale siding. Stage-3 mean 2.90 -> stage-5 mean 3.00.
