---
nrhp_ref: '74002024'
name: Hotel Wolf
state: wyoming
county: Carbon
city: Saratoga
address: 101 E. Bridge St.
gers_id: 75097e7c-d2d4-4176-983f-7d04e2342492
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: 'named candidate 0m point-in-footprint The Hotel Wolf, 545.0 m2,
  floors 3, bbox 22.8x28.9 m vs documented approx 60x95 ft (18.3x29.0 m): depth and
  L plan track, width wider (porch/saloon side)'
lon: -106.8073889
lat: 41.4545531
eave_height_m: 6.9
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002024
sculpt: sculpt.py
anchor:
  lon: -106.8073889
  lat: 41.4545531
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000700000067310cb3abb35ac09745178a2aba44407e8ae3c0abb35ac02f9c10df2eba44404402a150aab35ac0b85109f42eba44407fa72446aab35ac0108b620333ba4440d66ab4c1aeb35ac06f939bf232ba4440d66ab4c1aeb35ac0e41071732aba444067310cb3abb35ac09745178a2aba4440
  bbox:
  - -106.8075413
  - 41.4544205
  - -106.8072677
  - 41.4546818
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002024 - Hotel Wolf

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 2.80, footprintProblem `none`), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed. L-shaped 2-1/2 story brick-and-frame hotel, short leg facing Bridge St north, long leg facing WY130 west; steeply gabled roof, dormers, many plain rectangular windows; frame extension south end of west leg made it approx 95 ft deep x 60 ft wide; one central rear chimney; NE saloon entrance; wooden front porch with decorative east gable; painted Hotel Wolf sign on NW brick. Photos: east+north looking SW, rear looking north (HOTEL on south gable), north+west looking SE, 1900 north front.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[74002024] candidate 75097e7c-d2d4-4176-983f-7d04e2342492 v2 (545.0 m2, score 110.8, dist 0.0 m, name 'The Hotel Wolf'): named candidate 0m point-in-footprint The Hotel Wolf, 545.0 m2, floors 3, bbox 22.8x28.9 m vs documented approx 60x95 ft (18.3x29.0 m): depth and L plan track, width wider (porch/saloon side). footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

5 (judge fix): legs narrowed to documented 60 ft overall width (u -12.7..5.6, west/north faces on footprint edges) restoring readable L courtyard; gables steepened (west ridge 11.6 m/eave 6.9 m, north ridge 11.0 m), dormers enlarged; deep wooden north porch + east saloon porch with posts, dark sign bands with abstract lettering, decorative east gablet, distinct NE saloon door; brick-toned (mat wall) string/eave bands, dark painted-sign panels on NW west face and south gable; frame south extension distinguished in dark frame material with siding lines; varied window sizes with sills on fronts. FOOTPRINTS/anchor unchanged.

1 L massing west+front legs, intersecting steep gables, central chimney. 2 NE wrap porch with columns, regular rectangular windows north/west/east/courtyard/rear, dormers west and north slopes, front door. 3 brick string/eave bands, porch sign band, south-gable sign panel, porch brackets. Render viewed against the nomination photos; texture carries the wall colour.

## Palette / heights

Wall [0.5, 0.32, 0.26, 1] (brick texture carries wall colour), roof [0.3, 0.29, 0.28, 1], accent [0.16, 0.15, 0.14, 1]. Heights (stage 5): eave 6.9 m, total 11.6 m, estimated from nomination dimensions/photos where not documented.

## Gaps / unmodelled complex members

Sign lettering abstracted as ticks on dark panels; footprint width exceeds documented 60 ft, so stage-5 model sits inside the footprint's west/north edges and does not fill its east strip (porch/saloon side, see match). No Mapillary needed; NPS photos were sufficient for form (identity caveats above are footprint/record issues, not form).

## Judge reviews

# Independent stage-3 judge — 74002024 Hotel Wolf

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`3dc25ef4b67175d6e82d8bddf98ecf907ea3c000035903155822f30aafc221a0`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/74002024.txt`
  (Text/Photos PDFs alongside): L-shaped 2-1/2-story brick-and-frame hotel,
  short leg facing Bridge St north, long leg facing WY 130 west, steeply
  gabled roof with dormers, many plain rectangular windows, frame extension
  at south end of west leg giving approx. 95 ft deep x 60 ft wide, one
  central rear chimney after three were removed, NE saloon entrance, wooden
  front porch retaining decorative east-gable designs, painted "Hotel Wolf"
  sign on NW brick.
- Nomination photos `74002024-sheet.jpg` (east+north looking SW; rear
  looking north with HOTEL on south gable; north+west looking SE; 1900 north
  front): steep roof pitches, prominent gabled dormers, full wooden porch
  across the north front with sign band, tall narrow windows with light trim.
- `README.md`, `sculpt.py` (L prisms 15.6 m-wide west leg + 7.2 m front leg,
  gable ridges 11.0/10.4 m over 7.4 m eave, flat porch slabs, dormers,
  cream bands/sign panel), and `render.png` viewed against the photos.

## Identity / footprint

Identity confirmed: named Overture candidate "The Hotel Wolf", 0 m,
point-in-footprint, 545.0 m2, bbox 22.8 x 28.9 m vs documented approx.
18.3 x 29.0 m — depth and L plan track; width is wider (porch/saloon side).

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 2.5 |
| Openings/bays | 3.0 |
| Features | 2.5 |
| Materials/color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **2.8** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Roof/massing proportions: the legs are too fat (west leg 15.6 m wide inside
an 18.3 m documented overall width) so the L courtyard nearly vanishes, and
the gable rise (3.6 m over a 7.8 m half-span, ~25°) reads far shallower than
the steep pitches in every photo. The porch is a thin flat slab, not the
prominent wooden front porch with decorative gable.

## Fixes, in order

1. Narrow both legs toward the documented 60 ft overall width, restoring a
   readable L courtyard; steepen both gables toward photo pitch (raise
   ridge / lower eave) and enlarge dormers to match photo scale.
2. Rebuild the north/NE porch as a deeper wooden porch with posts, sign
   band and the decorative east gable; keep the NE saloon door distinct.
3. Replace cream string/eave bands and blank sign panel with brick-toned
   bands and a dark painted-sign panel on the NW brick / south gable.
4. Distinguish the frame south extension in material from the brick main
   block; vary window trim/sills per photos instead of uniform tall slots.

---

# Independent re-judge stage 5 — 74002024 Hotel Wolf

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (sha256
`aa50924681b4e273d447bcfc967f59a97c7501a7fcbc23f9bfc2be29cfc84f1a` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged.

## Evidence viewed

- Nomination text/photos from the shared Wyoming NPS cache
  (`74002024.txt`, `74002024-sheet.jpg`): L-shaped 2-1/2-story brick-and-frame
  hotel, short leg north to Bridge St, long leg west to WY 130, steep gables
  with dormers, approx. 95 x 60 ft with frame south extension, central rear
  chimney, NE saloon entrance, wooden front porch with decorative east
  gable, painted Hotel Wolf / HOTEL signs. Photos: east+north, rear, north+
  west, 1900 north front.
- Stage-5 `README.md` and `render.png` against those photos: legs narrowed
  to documented width, gables steepened (ridge 11.6 m / eave 6.9 m),
  dormers enlarged, deep north + east saloon porches with posts and dark
  sign bands, brick-toned bands, dark painted-sign panels, frame south
  extension distinguished, varied windows with sills.

## Identity / footprint

Identity confirmed: named Overture candidate "The Hotel Wolf", 0 m,
point-in-footprint, 545.0 m2, bbox 22.8 x 28.9 m vs documented approx.
18.3 x 29.0 m; depth and L plan track, extra width is the porch/saloon
side, which the narrowed model now leaves unfilled on the east strip.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).
Improved from stage-3 mean 2.80, still below the bar.

## Largest discrepancy

Roof and porch still read simplified against the photos: gable pitch and
dormers are closer but the corner gable infill reads as a plain brown
triangle, porch sign lettering is abstract ticks on a dark band rather than
the painted HOTEL WOLF sign, and the brick is a uniform brown with no
visible coursing variation. The L courtyard is restored in plan but is not
legible from the render viewpoint.

## Regression check

Stage 3 -> 5: overall width narrowed (accessor bbox 24.25 -> 20.6 m),
height raised slightly (11.3 -> 12.0 m accessor bbox) with steeper gables;
windows remain regular rectangles with sills, no over-complication, no
silhouette detail invented or lost (chimney, dormers, porch retained).
No regression found; the stage-3 fixes (narrow legs, steepen gables,
wooden porch, brick-toned bands, frame extension) are all present.
