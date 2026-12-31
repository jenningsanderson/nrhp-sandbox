---
nrhp_ref: '82001831'
name: Ferris Mansion
state: wyoming
county: Carbon
city: Rawlins
address: 607 W. Maple St.
gers_id: 819787a8-e285-487b-85c8-16550742ddc1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: REJECTED top candidate 5776744c (point-in-footprint, 75.6 m2,
  north of mansion) as the carriage house by size/position; reassigned to named candidate
  819787a8 v1 "George Ferris Mansion" (OpenStreetMap, 240.7 m2, 7.6 m from NRHP point,
  score 49.1, name-sim 0.67), rotated-rectangle outline 12.5x21.4 m in local frame
  with SE tower arc and front-porch inset; complex-partial, carriage house unmodelled
lon: -107.243261
lat: 41.7912857
eave_height_m: 8.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001831
sculpt: sculpt.py
anchor:
  lon: -107.243261
  lat: 41.7912857
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000120000007acac57391cf5ac0dbd1490048e54440983f958991cf5ac00be01c6448e54440dfeef66a91cf5ac01defe94548e54440cd83054191cf5ac064b5543948e54440bc18141791cf5ac01defe94548e54440864a6df390cf5ac0885d256948e5444074f684db90cf5ac0bd42d59e48e54440a47a21d390cf5ac0c3a3e8dc48e5444074f684db90cf5ac05ec4d21b49e54440bcea01f390cf5ac0fee9ab5049e5444027e60fbc90cf5ac02e9c5a6c49e544409e899fb591cf5ac0f6a402dd4de54440915fe40a94cf5ac038f6ecb94ce5444044c8d4b892cf5ac03537f0b446e5444086d1072692cf5ac0359314fd46e544409120014892cf5ac0c405459847e544407ab0202892cf5ac0cf3d35a847e544407acac57391cf5ac0dbd1490048e54440
  bbox:
  - -107.2434108
  - 41.7912203
  - -107.2432089
  - 41.7914387
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001831 - Ferris Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; `rounds/stage-1..3.gltf` retained untouched and still reproduced by `build(1..3)`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az 45) and visually compared with the nomination photos. No generic generator, no photo textures (brick texture carries wall colour), no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 PENDING RE-JUDGE** (stage-3 judge HELD 2.90, one-of-several), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (house view north, carriage house view east, front-porch detail looking east, house view looking west, interior). 2-1/2 story pressed-brick Queen Anne mansion (1899-1903, Barber and Klutz pattern-book design, Colorado pressed brick with Rawlins sandstone trimmings, tile roof), multi-gabled roof, circular porch, round tower, half-timbered gabled ends, large porches, art-glass hall/bath windows; carriage house is the simpler 2-1/2 story brick gabled building (brick-veneered stable). Iron fence/stone retaining wall are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[82001831]: top candidate 5776744c-c799-4576-8475-25ea3d4f3aa7 (point-in-footprint, 75.6 m2) explicitly rejected as the carriage house -- too small and north of the mansion, matching the simpler gabled carriage-house photo; reassigned to second candidate 819787a8-e285-487b-85c8-16550742ddc1 v1 named "George Ferris Mansion" (OpenStreetMap, 240.7 m2, 7.6 m from NRHP point, score 49.1, name-sim 0.67). Its outline is a rectangle rotated 18 deg, 12.5x21.4 m in the local frame, with the SE corner replaced by the tower arc and a front-porch inset -- converging with the photos. footprintProblem: `one-of-several` (complex-partial). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main brick block, west cross-gabled front bay, east cross-gable, round SE tower with conical roof and finial, circular porch, full front porch with pediment. 2 Openings/features: front door and arched windows, tower windows, east/west/rear window rhythms, porch columns, steps, chimneys, dormers. 3 Materials: sandstone foundation/belt/cornice bands, tower bands, porch rail, half-timber gable strips, corner quoins.

5 Judge fix (stage 4 = independent judge, HELD 2.90): SE corner rebuilt as a full-height round tower projecting proud of the south/east walls (brick below, plain wood-shingle band above, conical green-tile cap/finial above the main ridge) with the circular porch wrapped at its base (columns, balustrade chords, swag-frieze blocks); steep half-timbered main front gable restored as a pale field with dark timber pattern, matching half-timbered east gable; roof recoloured green glazed ceramic tile with ceramic cresting/finials at the ridge ends; red sandstone (accent) foundation, belt, quoins, sills and lintels instead of pale cream; pressed brick lightened; tall arched front windows replaced with 1/1 double-hung sash with leaded transoms (front, gable and tower faces), paneled door kept; east half-timbered open porch added over the side entrance. Render (SE, front + tower/east side) viewed against the photos: dominating round tower with circular porch, green tile roof, half-timbered gables and sash/transom rhythm now read; carriage house still absent (see gaps).

## Palette / heights

Stage 5: lighter red pressed-brick walls (brick texture carries the colour), green glazed ceramic tile roofs, dark red-brown accent (red sandstone + dark glass/doors), pale trim (porch/half-timber fields). Heights estimated from photos (no documented height): eave 8.6 m, main ridge 12.2 m, tower cone/finial 15.6 m.

## Gaps / unmodelled complex members

COMPLEX PARTIAL: carriage house (second contributing building, top-candidate footprint north) NOT modelled -- `one-of-several` label kept explicit in the shipped record (judge fix 4 alternative; FOOTPRINTS/anchor unchanged). Porch ornament (swags, balustrade, pediment carving), art glass and half-timber pattern abstracted; rear elevation inferred from plan/photos; dormer placement inferred. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Independent stage-3 judge — 82001831 Ferris Mansion

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`131a6df52b1d5bbe0d05db3a84892588866b5f78d7325c86721bf81d7409dc12`).

## Evidence viewed

- Nomination Section 7 in cache `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/82001831.txt`
  (Text/Photos PDFs alongside), incl. continuation p.4: 2-1/2-story
  pressed-brick Queen Anne (1899-1903, Barber and Klutz), multi-gabled
  roof, circular porch, round tower, half-timbered gabled ends, large
  porches; south front dominated by the three-story corner tower, with
  circular open porch, covered west entry porch and prominent
  half-timbered main gable; east half-timbered open porch over side
  entrance; red Colorado pressed brick, native red sandstone foundations/
  lintels/sills, third-story half-timbering, plain wood-shingle band on
  upper tower, **green glazed ceramic tile** roof with ceramic cresting/
  finials; windows largely 1/1 double-hung, some leaded-glass transoms,
  paneled wood doors. Carriage house: simpler 2-1/2-story brick gable.
- Nomination photos `82001831-sheet.jpg` (house looking north, carriage
  house looking east, front-porch detail looking east, house looking
  west, interior): tall round corner tower with bell/conical cap and
  finial rising well above the ridge, strongly modelled circular porch
  with swag frieze and balustrade, pedimented columned entry porch,
  steep cross-gables with patterned half-timber gable fields, dense
  Queen Anne ornament.
- `README.md`, `sculpt.py` (named 240.7 m2 footprint, 12.5x21.4 m rotated
  outline with SE tower arc and porch inset; eave 8.6 m, ridge 12.2 m,
  tower 15.6 m; carriage house unmodelled) and `render.png` viewed
  against the photos.

## Identity / footprint

Identity: sound for the mansion. Rejecting the 75.6 m2 point-in-footprint
candidate north of the house as the carriage house and taking the named
"George Ferris Mansion" candidate (240.7 m2, 7.6 m from NRHP point) is
well argued, and the tower-arc/porch-inset outline converges with the
photos. This is one member of a two-building listing; the carriage house
is not modelled, so the listing is complex-partial.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 2.5 |
| Features | 3.0 |
| Materials/color | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **2.9** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

The defining tower does not read: in the render the cone sits inset on
the roof with almost no visible three-story round tower body below it,
where Section 7 and both exterior photos have the tower dominating the
south front and carrying the circular porch at its base. Compounding
it, the roof is dark reddish-brown instead of the documented green
glazed ceramic tile, the front windows are tall arched openings instead
of 1/1 double-hung sash with transoms, and the half-timbered main gable
is reduced to a small cross-marked dormer-like field.

## Fixes, in order

1. Rebuild the SE corner as a full-height round tower (brick below,
   wood-shingle band above) projecting from the front corner, with the
   circular porch wrapped at its base and the conical cap/finial above
   the main ridge; restore the steep half-timbered main front gable.
2. Recolour the roof green glazed tile with cresting/finials; red
   sandstone (not pale cream) foundation, lintels and sills; lighten the
   pressed brick so coursing/trim contrast reads.
3. Replace tall arched front windows with 1/1 double-hung sash, leaded
   transoms where documented, and paneled doors; add the east
   half-timbered side porch.
4. Model the carriage house on its rejected-candidate footprint north
   of the mansion to complete the complex, or keep the one-of-several
   label explicit in the shipped record.

---

# Independent stage-5 re-judge — 82001831 Ferris Mansion

Re-judge did not sculpt this model. Completeness audit (fix worker
errored after writing stage-5 files): complete — `candidate.gltf`
byte-identical to `rounds/stage-5.gltf` (cmp clean; sha256
`b299c93bc9d5243d2894dde6b7bf5cdd3fb6aadd90a553f5c44cc867d9345886`),
README stage-5 section present (Stages ¶5, Stage-5 palette,
status `stage-5-pending-rejudge`), `render.png` present and newer
than the candidate. Judged on that basis.

## Evidence viewed

- Stage-3 judge above (HELD 2.90, `one-of-several`) and its fixes.
- Nomination Section 7 / photos in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/`
  (`82001831.txt`, `82001831-sheet.jpg`): 2-1/2-story pressed-brick
  Queen Anne, south front dominated by the three-story round corner
  tower with circular porch at its base, half-timbered main gable,
  east half-timbered side porch, red pressed brick, red sandstone
  foundation/lintels/sills, green glazed ceramic tile roof with
  cresting/finials, 1/1 double-hung sash with leaded transoms;
  carriage house the simpler gabled brick building.
- Stage-5 `README.md`, `sculpt.py` stage-5 markers, and `render.png`
  (SE view) against the photos.

## Identity / footprint

Identity: sound for the mansion, unchanged. Named "George Ferris
Mansion" candidate (240.7 m2, 7.6 m from NRHP point); the rejected
75.6 m2 point-in-footprint candidate north remains the unmodelled
carriage house, so the listing stays complex-partial.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.40** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled,
`one-of-several` kept explicit).

## Largest discrepancy

The stage-3 fixes landed — full-height projecting round tower with
circular porch wrapped at its base, green glazed tile roof with
cresting/finials, restored half-timbered front/east gables, 1/1 sash
with transoms, east side porch — but the tower cap is a plain steep
cone where the photos show a flared bell-shaped cap, the upper-tower
wood-shingle band does not read separately from the brick, and the
brick/sandstone palette still renders dark and low-contrast, so red
sandstone foundation, lintels and sills are not distinguishable from
the pressed brick. The carriage house remains absent.

## Regression check

No regression: stage-5 bounds 19.07 x 15.6 x 25.1 m vs stage-3
18.55 x 15.6 x 25.1 m (tower projection accounts for the growth),
vertex count up (24,168 vs 15,660 VEC3), no massing/opening loss;
arched-window removal and green recolour are the intended fixes.
