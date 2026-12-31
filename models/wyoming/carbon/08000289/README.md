---
nrhp_ref: 08000289
name: The Fossil Cabin
state: wyoming
county: Carbon
city: Medicine Bow
address: US 30, approx. 5 mi. east of Medicine Bow
gers_id: f6405fcc-e7d6-475a-a2aa-6765ded49210
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: named candidate 85c4de5b 'Fossil Bone Cabin' (15.4x13.1 m, 202.5
  m2) is ~4x the documented cabin plan (28 ft 4 in x 18 ft 4 in = 48 m2) and instead
  matches the Boylan Stone House (40 ft 4 in x 36 ft 5 in plus wing walls), so the
  OSM name sits on the house footprint; unnamed f6405fcc SW of it (10.2x7.0 m, 71.6
  m2, N-S long axis) is the cabin, modelled inset to documented dimensions. Both contributing
  buildings modelled; chicken house (3rd contributing) has no defensible candidate
lon: -106.073465
lat: 41.8650162
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000289.pdf
  nomination_photos: embedded in the Text PDF (Photos PDF not digitized separately,
    checked 2026-12-30)
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000289
  mapillary: street imagery by toebee, CC BY-SA 4.0, via graph.mapillary.com (site
    check only, no photo texture)
sculpt: sculpt.py
anchor:
  lon: -106.073465
  lat: 41.8650162
  method: footprint-ring-vertex-mean of cabin footprint (sculpt origin, never NRHP
    point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000005000000d4b7cce9b2845ac006c71b4fbaee44402d87cc4bb4845ac04dbb9866baee4440747b4963b4845ac096bb8564b7ee44401bac4901b3845ac0ba07324cb7ee4440d4b7cce9b2845ac006c71b4fbaee4440
  bbox:
  - -106.07351
  - 41.8649688
  - -106.07342
  - 41.8650635
publishable: false
gers_ids:
- f6405fcc-e7d6-475a-a2aa-6765ded49210
- 85c4de5b-066b-41b8-8f05-b8a4e2e58783
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000289 - The Fossil Cabin (+ Boylan Stone House)

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Two contributing buildings modelled in one sculpt, rooted on their two footprints (both in `FOOTPRINTS`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view: cabin east front + house south front/east side) and compared with the nomination photos. No generic generator, no photo textures. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 3.00, footprintProblem `one-of-several`), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text PDF fetched sequentially with pauses to the shared Wyoming NPS cache 2026-12-30 (200, no 429); the Photos PDF is not digitized separately, but the Text PDF embeds the photo pages, which were viewed (site overviews from US 30, cabin east front, north/south sides, west rear, interior, house south front, east/west sides, north rear, house+garage, chicken coop; 2006-2007, Richard Collier). Section 7: **Fossil Cabin** (1932, contributing), one storey, 28 ft 4 in x 18 ft 4 in, faces east per photo captions (Section 7 text says southwest), walls primarily of dinosaur bones (5,796) in random courses with wide mortar joints, no visible foundation, no chimney; east facade three bays — paired 4/1 double-hung, 3 ft 4 in door with three divided lites, single 4/1 double-hung — concrete-overlay sills, wood frames without surrounds; west rear two 3-lite fixed windows, north side paired 4/1 plus single 3-lite fixed, south side two 4/1; asphalt-shingle gable roof (1987, replacing the original flat roof), ridge N-S, plain gable ends; picket fence at front (not modelled). **Stone House** (c.1932, contributing): 1.5-storey gable-roofed frame building sided with sandstone, 40 ft 4 in x 36 ft 5 in, short wing wall at the SE and SW ends of the south front extending the facade to 70 ft 3 in, a small rock shed built into each wing wall on the north side with a small door, paired double-hung windows on the facade and single double-hung elsewhere, one facade entrance, double door on the north to the basement (grade slopes south to north), weatherboard gable ends above the stone. **Chicken house** (contributing, 23 x 17 ft 8 in, wood sided with sandstone slabs, crudely crenellated parapet, plywood-covered openings) — **not modelled**, no defensible footprint. Garage is non-contributing, not modelled.

## Match decision / footprintProblem evidence

The named candidate does not survive scrutiny as the cabin: `85c4de5b-066b-41b8-8f05-b8a4e2e58783` v1 "Fossil Bone Cabin" (OSM, 14.0 m from NRHP point) is 15.4 x 13.1 m / 202.5 m2, roughly four times the documented cabin area, while it fits the Stone House plan (12.3 x 11.1 m) plus its wing walls; the OSM name evidently sits on the house footprint. Unnamed `f6405fcc-e7d6-475a-a2aa-6765ded49210` v1 (OSM, 29.0 m, 10.2 m N-S x 7.0 m, 71.6 m2) SW of the house matches the cabin's position (west of the house, east front to the parking lot, per Section 10 boundary text and photos) and N-S long axis, though oversize against the documented 8.64 x 5.59 m — the cabin is modelled inset to documented dimensions inside it. Third candidate `1f1c2c46` NE (7.3 x 2.9 m) fits neither the chicken house (7.0 x 5.4 m) nor the garage (6.8 x 3.8 m) plan and was rejected. Identity confidence: **high** for the house, **medium-high** for the cabin. footprintProblem: `one-of-several` (cabin + house modelled, chicken house unmodelled). Anchor is the cabin footprint ring vertex-mean; the house is offset +22.2 m E, +17.2 m N from the anchor per the two footprint centroids. 2017 Mapillary imagery (toebee, CC BY-SA 4.0) confirms the site layout from US 30.

## Stages

5 (judge fix): wing walls lowered/thinned to 1.05 m high × 0.35 m with stone caps (well below sill mid-height), overall facade kept at HX±10.7 m = 21.4 m = documented 70 ft 3 in (not overshot), rock sheds shrunk (2.5 × 1.55 m, 1.85 m) and set behind the walls; geometric coursing so materials read — cabin random courses with wide pale mortar joints, house sandstone with darker sparser joints, weatherboard (trim) gable ends with siding lines on the house; cabin 4/1 upper-sash lite bars, concrete sill overlays and dark sign board with abstract letter ticks; house facade windows split into true pairs. Chicken house still unmodelled (no defensible footprint, not invented). FOOTPRINTS/anchor unchanged.

1 Massing: cabin block at documented plan + N-S gable; house block + E-W gable, south wing walls with rock sheds and shed roofs. 2 Openings/features: cabin east-front paired window/door/single window, west/north/south windows per Section 7; house south paired windows + entrance + steps, north basement double door and windows, gable-end windows both storeys, shed doors, chimney. 3 Materials: cabin eave/sill band and sign board over the door, house foundation and cornice bands, wing-wall caps. Render (SE) viewed: cabin three-bay east front and house south front with wing walls read against the photos; stone texture carries the bone/sandstone colour.

## Palette / heights

Tan-grey bone/sandstone walls (stone texture carries the colour), dark asphalt-shingle roofs, pale concrete trim, dark glazing. Cabin eave 3.0 m, ridge 4.35 m; house eave 3.6 m, ridge 6.2 m — estimated from photos and documented plans (no ML heights on either footprint).

## Gaps / unmodelled complex members

Chicken house (contributing) unmodelled for lack of a defensible footprint; garage (non-contributing) and fences/signage not modelled. Stage-5: bone/sandstone coursing modelled geometrically (stone texture still carries wall colour, no photo texture); weatherboard gable ends in trim with siding lines; wing walls at photo height.

## Judge reviews

# Independent stage-3 judge — 08000289 The Fossil Cabin

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`c6c9f91852f524de7b23bd04dafa48f7bd319da9d3d67be370523abad3973e1e`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/08000289.txt`
  (Text PDF alongside, photos embedded): Fossil Cabin (1932, contributing),
  one storey, 28 ft 4 in x 18 ft 4 in, walls primarily of dinosaur bones in
  random courses with wide mortar joints, no visible foundation, no chimney;
  three-bay facade (paired 4/1 double-hung, 3 ft 4 in door with three divided
  lites, single 4/1), concrete-overlay sills, wood frames without surrounds;
  asphalt-shingle gable roof (1987, replacing the original flat roof). Boylan
  Stone House (c.1932, contributing): 1.5-storey sandstone-sided frame,
  40 ft 4 in x 36 ft 5 in, short wing wall at each end of the south front
  extending the facade to 70 ft 3 in with a small rock shed in each, paired
  double-hung facade windows, weatherboard gable ends. Chicken house
  (contributing, 23 x 17 ft 8 in, crudely crenellated parapet) also listed;
  garage non-contributing.
- Nomination photos `08000289-sheet.jpg` (site overviews, cabin east front /
  sides / rear / interior, house south front / sides / rear, house+garage,
  chicken coop; 2006–2007): coarse bone coursing is the cabin's defining
  surface; the house wing walls are low stone walls, well below eave height.
- `README.md`, `sculpt.py` (cabin at documented 5.59 x 8.64 m inset in its
  footprint, eave 3.0 m / ridge 4.35 m; house 12.3 x 11.1 m at +22.2 m E,
  +17.2 m N, eave 3.6 m / ridge 6.2 m; wing walls 2.5 m tall with rock sheds)
  and `render.png` (SE view) viewed against the photos.

## Identity / footprint

Identity accepted: the named candidate `85c4de5b-066b-41b8-8f05-b8a4e2e58783`
"Fossil Bone Cabin" (15.4 x 13.1 m, 202.5 m2) is ~4x the documented cabin
plan and instead matches the Stone House plus wing walls — the OSM name sits
on the house footprint. Unnamed `f6405fcc-e7d6-475a-a2aa-6765ded49210`
(10.2 x 7.0 m, N–S long axis) SW of it is the cabin, modelled inset to
documented dimensions. Both contributing buildings are modelled; the
contributing chicken house has no defensible candidate and is unmodelled.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 2.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.0** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Materials and wing walls: both buildings render as smooth flat tan blocks —
the dinosaur-bone coursing that is the cabin's whole significance, and the
sandstone siding of the house, do not read at all — while the house wing
walls are modelled as 2.5 m solid slabs nearly at eave height, far heavier
and taller than the low stone wing walls in the photos, so the house front
reads as a walled compound rather than a house with short wing walls.

## Fixes, in order

1. Lower and thin the wing walls to photo height (well below the sills'
   mid-height), keeping the rock sheds small and set behind them; check the
   70 ft 3 in overall facade length is not overshot.
2. Make the bone/sandstone coursing read: stronger stone texture scale and
   contrast on the cabin (random courses, wide mortar joints), distinct
   sandstone on the house, weatherboard gable ends above the stone.
3. Sharpen cabin detail against Section 7 (4/1 lite pattern, concrete sill
   overlay, sign board) and house facade rhythm; model the chicken house
   only if a defensible footprint is found — do not invent one.

---

# Independent re-judge stage 5 — 08000289 The Fossil Cabin

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (cmp clean; sha256
`4ef94cdb0b2d8ff10a4f5216a7009f29c5b07a54391f9144fbd737bf9a49f4ed` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged. No NPS
fetch and no Overpass use by this re-judge; cached evidence only.

## Evidence viewed

- Nomination Section 7 and embedded photos in the shared Wyoming NPS cache
  (`08000289.txt`, `08000289-sheet.jpg`): Fossil Cabin (1932), one storey,
  28 ft 4 in x 18 ft 4 in, dinosaur-bone walls in random courses with wide
  mortar joints, three-bay east facade (paired 4/1, divided-lite door,
  single 4/1), concrete-overlay sills, asphalt-shingle gable roof; Boylan
  Stone House (c.1932), 1.5-storey sandstone-sided frame, 40 ft 4 in x
  36 ft 5 in, short low wing wall at each end of the south front extending
  the facade to 70 ft 3 in with a small rock shed in each, paired facade
  windows, weatherboard gable ends; contributing chicken house also listed.
- Stage-5 `README.md`, `sculpt.py` `build5()` and `render.png` (SE view)
  against those photos: wing walls lowered/thinned to 1.05 m x 0.35 m with
  stone caps at documented 70 ft 3 in overall facade, rock sheds shrunk
  and set behind the walls, geometric coursing on both buildings (wide
  pale mortar joints on the cabin, darker sparser joints on the house),
  weatherboard gable ends with siding lines, cabin 4/1 lite bars, concrete
  sill overlays and sign board, house facade windows split into true pairs.

## Identity / footprint

Identity accepted, unchanged from stage 3: named candidate
`85c4de5b-066b-41b8-8f05-b8a4e2e58783` "Fossil Bone Cabin" (15.4 x 13.1 m,
202.5 m2) matches the Stone House plus wing walls, so the OSM name sits on
the house footprint; unnamed `f6405fcc-e7d6-475a-a2aa-6765ded49210`
(10.2 x 7.0 m, N-S long axis) SW of it is the cabin, modelled inset to
documented dimensions. Both contributing buildings are modelled; the
contributing chicken house still has no defensible candidate and is
unmodelled — not invented.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.40** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled
one-of-several). Improved from stage-3 mean 3.00 — wing walls and
materials no longer hold it back; footprint fit (chicken house unmodelled,
cabin inset in an oversize outline) keeps the mean just below the bar.

## Largest discrepancy

Coursing now reads, but as regular ashlar-like courses rather than the
cabin's random dinosaur-bone work with wide mortar joints, and it reads
more strongly on the house than on the cabin whose bone walls are the
significance; the low wing walls still read as long solid walls rather
than short stone wings with sheds tucked behind. The unmodelled
contributing chicken house remains the completeness gap.

## Regression check

Stage 3 -> 5: accessor bbox essentially unchanged (x-max 32.90 -> 32.93 m,
height 6.85 m both), overall facade held at the documented 70 ft 3 in and
not overshot; regular windows stay regular and gained 4/1 bars/sill
overlays, house pairs split correctly, no feature lost. The geometric
coursing is a mild over-regularisation, not a regression. No regression
found.
