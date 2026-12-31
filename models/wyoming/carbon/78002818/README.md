---
nrhp_ref: '78002818'
name: Virginian Hotel
state: wyoming
county: Carbon
city: Medicine Bow
address: U.S. 30
gers_id: 85cfe185-d616-4280-b07b-a21b24015db4
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: named candidate The Virginian Hotel 13.9m from NRHP point, 666.9
  m2, 31.7x20.8 m rectangle rotated approx 15 deg; point-in candidate a7b7c820 east
  is the joined Elkhorn/annex side and is rejected for the main block; north/east
  additions are separate footprints, not modelled
lon: -106.2007161
lat: 41.8959025
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002818.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002818.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002818
sculpt: sculpt.py
anchor:
  lon: -106.2007161
  lat: 41.8959025
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000050000002db6a4fed58c5ac00b197e26b1f2444054ef5f0fdc8c5ac02a5206b3aef24440d12ae917db8c5ac0f70e6db6a8f2444052d7dafbd48c5ac0d8d5e429abf244402db6a4fed58c5ac00b197e26b1f24440
  bbox:
  - -106.2009314
  - 41.8957737
  - -106.2004995
  - 41.8960312
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002818 - Virginian Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 3.40, footprintProblem `none`), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed. 3-1/2 story rectangular Renaissance Revival hotel facing south, beige textured concrete blocks made on site, symmetrical fenestration, rectangular openings aligned vertically/horizontally, wide projecting cornices, dentils, smooth quoins/sills/lintels, two shallow hipped tile (metal) roofs - one over third story, one over stepped-back attic fourth level, one block chimney north lower roof, ground fixed plate glass with transoms, upper double-hung 1/1, central double-door entrance, fire escapes east/west. East 1-story Elkhorn Bar joined 1934 and north extensions are additions, not main block. Photos: south main facade looking north, main facade looking west; interiors not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[78002818] candidate 85cfe185-d616-4280-b07b-a21b24015db4 v1 (666.9 m2, score 48.1, dist 13.9 m, name 'The Virginian Hotel'): named candidate The Virginian Hotel 13.9m from NRHP point, 666.9 m2, 31.7x20.8 m rectangle rotated approx 15 deg; point-in candidate a7b7c820 east is the joined Elkhorn/annex side and is rejected for the main block; north/east additions are separate footprints, not modelled. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

5 (judge fix): both cornices deepened with real projection + dark shadow gap, dentil rows under main and attic cornices on all faces; east/west fire escapes rebuilt with stair flights between levels, drop stair, rails at both levels (outer + ends) and stepped support brackets; side/rear ground-floor openings and rear service door added; full-height corner strips replaced with alternating quoin blocks; smooth trim sills/lintels on south front and side sills; walls lightened toward beige (ashlar texture carries colour), hips given tile tone with eave/ridge profile bands; attic stepped back further (22.4x12.2 m) and lowered, toning down its prominence. FOOTPRINTS/anchor unchanged.

1 32x20.4 m main block in rotated frame, stepped attic, two shallow hipped roofs, chimney. 2 south 8-bay rhythm with plate glass/central double door, side/rear/attic windows, fire-escape platforms/rails east+west. 3 projecting cornices, belt bands, corner quoins, dentil brackets. Render viewed against the nomination photos; texture carries the wall colour.

## Palette / heights

Wall [0.87, 0.79, 0.65, 1] (ashlar texture carries wall colour), roof [0.56, 0.37, 0.27, 1] (tile tone), accent [0.2, 0.17, 0.14, 1]. Heights (stage 5): eave 11.0 m, total 14.6 m, estimated from nomination dimensions/photos where not documented.

## Gaps / unmodelled complex members

East Elkhorn Bar and north extensions (separate footprints) not modelled; attic window count inferred from photos/text. No Mapillary needed; NPS photos were sufficient for form (identity caveats above are footprint/record issues, not form).

## Judge reviews

# Independent stage-3 judge — 78002818 Virginian Hotel

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`e57ab64a82e5de7d424d4cd294ddfe7c95170503f6ec07f68359a9fc3f3f3b95`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/78002818.txt`
  (Text/Photos PDFs alongside): 3-1/2-story rectangular Renaissance Revival
  hotel facing south, beige textured concrete blocks made on site,
  rectangular openings aligned vertically/horizontally, wide projecting
  cornices, dentil row, smooth quoins/sills/lintels, two shallow hipped
  tile (metal) roofs over third story and stepped-back attic fourth level,
  one block chimney on north lower roof, ground fixed plate glass with
  transoms, upper double-hung 1/1, fire escapes east and west; east
  1-story Elkhorn Bar (joined 1934) and north extensions are additions.
- Nomination photos `78002818-sheet.jpg` (south main facade looking north;
  main facade looking west; interiors not modelled): strongly projecting
  cornice shadow line, light rusticated blockwork, regular bays, side
  fire escape with stairs.
- `README.md`, `sculpt.py` (32 x 20.4 m block, stepped attic, two shallow
  hips, 8-bay south front, side/rear/attic windows, fire-escape slabs,
  cornice/belt bands, corner strips, south brackets), and `render.png`
  viewed against the photos.

## Identity / footprint

Identity confirmed for the main block: named candidate "The Virginian
Hotel", 13.9 m from NRHP point, 666.9 m2, 31.7 x 20.8 m rectangle rotated
approx. 15°. The point-in candidate to the east is the joined
Elkhorn/annex side, correctly rejected; north/east additions are separate
footprints and unmodelled, which is acceptable for the main block.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 2.5 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.4** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).
Close to the bar — features are what hold it back.

## Largest discrepancy

The defining Renaissance Revival features are under-modelled: cornices read
as thin bands rather than wide projecting shadow-casting cornices, dentils
appear only as small south brackets, quoins are full-height corner strips
instead of alternating smooth blocks, and the east/west fire escapes are
floating black slabs with a top rail only — no stairs, no lower rails.
Side and rear ground floors are blank in the render.

## Fixes, in order

1. Deepen both cornices (real projection + shadow gap) and run a dentil
   row under the main cornice on all faces, not just the south.
2. Rebuild fire escapes with stairs between levels, rails at both levels
   and support brackets; add side/rear ground-floor openings.
3. Replace full-height corner strips with alternating quoin blocks; add
   smooth sills/lintels contrasting the textured block.
4. Lighten walls toward beige and make block texture/rustication visible;
   give the shallow hips a tile tone/profile instead of flat brown slabs,
   and tone down the attic level's prominence behind the lower cornice.

---

# Independent re-judge stage 5 — 78002818 Virginian Hotel

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (sha256
`c917888b370df538bf3a6e89fcc6bb3650494f1ac545bfa06b05f032dc6b6daf` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged.

## Evidence viewed

- Nomination text/photos from the shared Wyoming NPS cache
  (`78002818.txt`, `78002818-sheet.jpg`): 3-1/2-story rectangular
  Renaissance Revival hotel facing south, beige textured concrete block,
  symmetrical aligned openings, wide projecting cornices with dentils,
  smooth quoins/sills/lintels, two shallow hipped tile roofs over third
  story and stepped-back attic, block chimney, ground plate glass with
  transoms, upper 1/1 double-hung, central double door, east/west fire
  escapes; Elkhorn Bar east and north extensions are additions. Exterior
  photos: south facade, main facade looking west (interiors not modelled).
- Stage-5 `README.md` and `render.png` against those photos: both cornices
  deepened with shadow gap and dentil rows, fire escapes rebuilt with
  stair flights/rails/brackets, side/rear ground openings added,
  alternating quoin blocks, trim sills/lintels, beige walls, tile-toned
  hips, attic stepped back further and lowered.

## Identity / footprint

Identity confirmed for the main block: named candidate "The Virginian
Hotel", 13.9 m from NRHP point, 666.9 m2, 31.7 x 20.8 m rectangle rotated
approx. 15 degrees; the point-in candidate east is the joined
Elkhorn/annex side, correctly rejected, and north/east additions remain
separate unmodelled footprints.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

Verdict: **PASS** (bar: mean >= 3.5, no category < 3, footprint >= 3 —
met exactly; under ship-everything it ships either way, honestly
labelled). Improved from stage-3 mean 3.40, where features held it back.

## Largest discrepancy

Cornice projection and dentils are present but still read thinner than the
deep shadow-casting cornice in the photos, and the rusticated concrete
block texture is not legible at render scale — walls read flat grey-beige
and the shallow hips as flat tile-toned slabs. Attic windows are very
small relative to the main bays.

## Regression check

Stage 3 -> 5: accessor bbox grew modestly (37.88 x 29.66 -> 39.29 x
31.06 m) from cornice projection and rebuilt fire-escape stairs, height
slightly lowered (15.0 -> 14.56 m) as the attic was toned down; regular
square/rectangular windows stay regular, quoins improved from full-height
strips to alternating blocks, no feature lost. No regression found.
