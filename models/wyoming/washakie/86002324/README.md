---
nrhp_ref: '86002324'
name: Ten Sleep Mercantile
state: wyoming
county: Washakie
city: Ten Sleep
address: Second and Pine Sts.
gers_id: 8304e790-9da4-4f27-a09e-10f1d8df09ed
status: finished
held_reason: null
lon: -107.4496558
lat: 44.03427904
eave_height_m: 7.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002324
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.4496558
  lat: 44.03427904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000005f43705cc6dc5ac01fbaa0be6504464005c4245cc8dc5ac01fbaa0be6504464005c4245cc8dc5ac01195a1855f0446405f43705cc6dc5ac01195a1855f0446405f43705cc6dc5ac01fbaa0be65044640
  bbox:
  - -107.449729
  - 44.0341651
  - -107.449607
  - 44.034355
publishable: true
---

# 86002324 - Ten Sleep Mercantile

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** after stage-5 fix round (see below).

## Evidence (Section 7 + addendum read; Photos 1/3 viewed)

- 1905 two-storey balloon-frame store, stucco over wood cladding/clapboard,
  tall narrow deep rectangle, concrete foundation, plain wooden watertable,
  stepped recessed double-door entrance with sidelights, fixed display
  windows with ornamented kickplates, clerestory transom, corrugated-metal
  shed awning over the storefront, three upper facade double-hung windows,
  bracketed cornice with frieze, stepped side parapets following the
  single-pitch flat asphalt roof rising to the front, east hooded stair to
  second storey, west three upper windows, east band of two, rear two
  windows + door, chimney mid-west on roof. Photo 1: front viewed looking
  north across 2nd St (front faces south); Photo 3: west side, dark lower band.

## Match decision

Top candidate `58c3e6ba` (141.5 m2 L, 15.9 x 10.8 m wider-than-deep at the
NRHP point) **rejected**: wrong proportions for a tall narrow deep store.
Reassigned to `8304e790` (206.4 m2, 9.8 x 21.0 m): Overture name is exactly
'Ten Sleep Mercantile' and its centroid 44.034260,-107.449668 matches the
published location 44.034255,-107.449671 essentially exactly; the NRHP
locator point is ~147 m NW in error. Name + coordinate + size convergence;
anchor unverified.

## Stages

1. Massing: narrow-deep block, tall south front parapet, stepped side
   parapets, single-pitch roof, storefront awning.
2. Openings/features: recessed double door, display windows, transom, three
   upper facade windows, side/rear windows and doors, east hooded stair.
3. Materials/refinement: bracketed cornice, watertable, kickplates, dark
   west lower band, roof chimney, entrance steps. Candidate = stage 3.

## Palette / heights

Cream clapboard/stucco, grey asphalt roof/awning, dark glazing.
Storefront 4.0 m, rear eave 7.2 m, front parapet 8.7 m.

## Gaps

- East hooded stair simplified; stucco-vs-clapboard finish varies by source
  (nomination says light stucco over wood; photos read as clapboard).

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 4: mean 3.40 HELD (massing 3.5, openings 3.0, features 2.5,
materials 3.5, footprint fit 4.5); largest discrepancy east hooded stair
+ segmented awning + over-tall upper windows. Changes, largest first:
(1) east hooded stair rebuilt as a continuous enclosed stair along the
east elevation (solid base, sloped cheek walls, single hood roof, foot
door, stair windows, landing with second-storey door into the building);
(2) single continuous shed awning (panel step removed) with front-edge
hangers, stepped recessed double door with sidelights and two steps;
(3) upper sash shortened 2.1 -> 1.65 m and regularised (facade x3, west
x3, east x2, rear x2), divided clerestory transom band, kickplates as
pale panels with recessed dark rectangles; (4) bracketed cornice/frieze
strengthened (9 brackets), stepped parapet caps added, dark west lower
band retained with cap strip (verified in code; render viewpoint is SE
so west band is not visible in render.png). Render: z-buffer render from
SE (front + east stair); earlier segmented awning gablets / bowtie
windows were painter-sort artefacts, not geometry. Skipped: none of the
judge fixes; west/rear verification render not saved (single render.png
kept at the stair viewpoint). Candidate = stage 5
(`rounds/stage-5.gltf`), status **pending-rejudge**.

## Judge reviews

# JUDGE — 86002324 Ten Sleep Mercantile

Independent judge (not the sculptor), 2026-12-30. Very critical pass per repo
SKILL.md judge loop. Evidence: nomination Section 7 (cache Text PDF/txt) and
Photos viewed; render.png and sculpt.py inspected. No sculpt.py/README edits.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule applies: HELD means below bar / iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 2.5 | 3.5 | 4.5 | 3.40 | **HELD** |

## Identity check (separate from geometry)

STRONG — not provisional. Overture name exactly 'Ten Sleep Mercantile', centroid essentially matches published coordinates; NRHP locator ~147 m NW is the error. Anchor still unverified.

## Evidence summary

Section 7 + addendum: 1905 two-storey balloon-frame store, stucco over wood, tall narrow deep rectangle, concrete foundation, plain watertable, stepped recessed double door with sidelights, fixed display windows, ornamented kickplates, clerestory transom, corrugated shed awning, three upper facade double-hung windows, bracketed cornice/frieze, stepped side parapets, single-pitch flat asphalt roof rising to front, east hooded stair, west three upper windows, east band of two, rear two windows+door, chimney mid-west. Photos 1/3 viewed (front south; west dark lower band, three upper windows).

## Largest discrepancy

East hooded stair is a floating box with detached steps at the rear, and the corrugated storefront awning renders as segmented gablets rather than one shed awning; upper facade windows are over-tall (2.1 m) black bowties vs the photo's modest double-hung sash.

## Regression / detail check

Regression/detail: stage-3=candidate; cornice/kickplate/watertable additions are present in code but barely legible in render. Door is flat, not stepped/recessed with sidelights; transom/kickplates merge into storefront glazing; bracketed cornice lacks prominence; dark west band not verifiable from render viewpoint. Massing/footprint are the strengths.

## Specific fixes (next round, in order)

1. Rebuild east hooded stair as a continuous enclosed stair along east elevation to second-storey door.
2. Single continuous shed awning with tie rods; recess double door with sidelights and steps.
3. Shorten/regularise upper sash windows (facade x3, west x3, east x2) with frames; make transom and recessed-rectangle kickplates distinct.
4. Strengthen bracketed cornice/frieze and stepped parapet caps; verify dark west lower band and chimney position from west/rear render.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop. Section 7 + addendum read; Photos 1/3/5 and render.png viewed;
sculpt.py inspected for hidden elevations. Render artefacts discounted —
only geometry scored. Candidate = rounds/stage-5.gltf (hash-verified).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| Mean | 3.70 |

Verdict: PASS

Identity flag: STRONG — exact Overture name 'Ten Sleep Mercantile',
centroid essentially matches published coordinates; NRHP locator ~147 m NW
is the error. Anchor still unverified (flagged, not an identity doubt).

Improved/regressed: IMPROVED vs stage 4 (3.40 -> 3.70), no regression.
East hooded stair is now a continuous enclosed volume along the east
elevation with foot door, cheek windows and landing; awning is one
continuous shed; upper sash shortened/regularised (facade x3, west x3,
east x2, rear x2 in code); recessed double door with sidelights, divided
transom, kickplates, bracketed cornice and stepped parapet caps present.
Remaining crudities, none below the bar: the stair hood is an over-dominant
dark ramp and the stair protrudes east of the footprint outline (hence
footprint 4.0, not 4.5), cornice brackets and watertable are barely
legible, the transom is largely hidden under the awning, display glazing
and kickplates read as black grids, and the roof chimney is a black box
rather than a masonry stack. Dark west lower band is in code but not
visible from the SE render viewpoint.

## Largest remaining discrepancy

The east hooded stair, though now continuous, reads as a solid dark ramp
bolted onto the elevation rather than a hooded stairway, and it sits
outside the matched footprint — the one place where the model outgrows its
excellent narrow-deep footprint fit. Softening the hood pitch/colour,
articulating the cheek wall, and confirming whether the stair belongs
inside the Overture outline would lift features/footprint further; the
bracketed cornice/frieze also deserves more prominence against Photo 1.
None of this blocks the pass: massing, storefront, fenestration counts and
footprint now match Section 7 and the photos at map scale.
