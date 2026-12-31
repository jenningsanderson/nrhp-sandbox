---
nrhp_ref: '90001388'
name: First National Bank of Meeteetse
state: wyoming
county: Park
city: Meeteetse
address: 1033 Park Ave.
gers_id: 018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: wyoming-matches.json candidates all score 0, nearest 291.6 m (NRHP
  point -108.85855,44.15231 is ~1.2 km SE of the building, apparently corrupt); local
  Overture extract overture-wy-00039.json named 'First National Bank Museum' 018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3
  v2 at 1033 Park Ave. (44.15704,-108.87242), pentagon with canted entry corner rotated
  ~40 deg to cardinal as built, height 5.25 m
lon: -108.8724342
lat: 44.1570462
eave_height_m: 7.9
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001388
sculpt: sculpt.py
anchor:
  lon: -108.8724342
  lat: 44.1570462
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  version: 2
  wkb: 01030000000100000006000000b16ce690d4375bc0993ad9171a144640c2e8a859d6375bc0b05cca541c144640bb3c4272d7375bc0818241881a1446403fdc7af2d5375bc0e7678fbc18144640f874d080d5375bc08e6445c318144640b16ce690d4375bc0993ad9171a144640
  bbox:
  - -108.8725248
  - 44.1570049
  - -108.872349
  - 44.1571146
publishable: true
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001388 - First National Bank of Meeteetse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified; stages 1-3 byte-identical to the judged versions). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix done, pending re-judge**, publishable false. footprintProblem: `none`.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1984/85: front/side view NE at south front + west side, streetscape, rear/side view SE). 1901 two-story Late Victorian commercial bank on NE corner of Park and Warren, corner entry on canted facade, running-bond red brick, poured concrete foundation, brick parapet above flat gravel/tar roof, decorative projecting-brick pilasters flanking entry and at SE corner. Fenestration 1-over-1 double-hung, sandstone lug sills, segmental soldier-course arches: west elevation six windows in vertical/horizontal symmetry plus single entry at north end (paneled door, stained-glass small lights, screen door, transom); south second story and canted facade paired windows with continuous lug sills; south first story large fixed pane with rounded half-circle stained-glass top outlined in soldier/rowlock brick. Main entry double paneled doors with transom, raised 'BANK' letters below paired windows, '1901' above under soldier arch. East elevation solid brick, no openings (adjacent building razed 1989); north alley elevation with enclosed wooden stair to second story. Note: nomination boundary text says 133 Park Avenue (Lots 22-24 Block 9); NRIS address is 1033 Park Ave.

## Match decision / footprintProblem evidence

All wyoming-matches.json candidates score 0 (nearest 291.6 m) because the NRHP point (-108.85855, 44.15231) sits ~1.2 km SE of the building and is apparently corrupt — none of those candidates is the bank. Searching the local Overture extracts found exactly one named "First National Bank Museum" footprint, 018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3 v2 (OpenStreetMap + Microsoft ML Buildings, height 5.25 m), at (-108.87243, 44.15705) — 1033 Park Ave., NE corner of Park and Warren. Its pentagon outline has the canted entry corner and the ~40 deg rotation to cardinal documented in the photos, so identity is firm by name/address/plan despite the corrupt NRHP point; footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified. Audit 2026-12-30 corrected the surviving sculpt.py elevation mapping (west six windows + north-end entry on the long SW side, south arched window on the short SE side, solid-brick east on the long NE side, alley windows/stair on the NW side) before rendering.

## Stages

1 Massing: two-story brick pentagon with canted corner, parapet, flat roof, enclosed north stair block. 2 Openings/features: canted double entry + transom + paired windows, south arched fixed window + paired windows, west six 1-over-1 windows + north-end entry, north alley windows; east solid. 3 Materials: parapet cap, corbelled cornice, pilasters, BANK/1901 panels (unlettered), continuous lug sills, soldier-arch ticks, concrete foundation. Render (SW) viewed against the 1984 NE-view photo: west six-window rhythm, north-end entry and canted entry corner read correctly; brick texture carries the red wall colour.

5 Judge fix (HELD 3.40): pale cornice/foundation stripes removed — stepped corbelled-brick cornice with brick dentils, brick parapet raised to 8.28 (thin stone coping 8.4) clearly above the 7.55 flat roof plane, projecting-brick pilasters with stepped caps at the cant and SE corner, thin dark concrete foundation at grade. All sash true 1-over-1 (glass + dark meeting rail, no four-pane grids), flush soldier-course arches (brick strip + joint ticks, not protruding), continuous sandstone lug sills under paired cant/south windows. Raised stone BANK lettering below the cant paired windows and 1901 above them (pixel-stroke letters proud of the brick, no blank panels). Brick lightened/warmed for stage 5 only (wall 0.70/0.40/0.28, trim 0.72/0.62/0.47; stages 1-3 unchanged), amber stained glass (trim material) in the south half-circle, cant transom and west entry lights. Enclosed north stair tucked against the alley elevation in wood tones with board joints. Render from the documented looking-northeast viewpoint (az 82) viewed: cant entry + BANK/1901, south arched window with paired windows over it, and west six-window elevation read together.

## Palette / heights

Mid-red brick (brick texture; stage-5 wall 0.70/0.40/0.28), dark flat roof, sandstone trim, dark sash, amber stained glass. Heights photo-estimated: roof plane 7.55 m, parapet 8.28 m, coping/total 8.4 m (stage 3: parapet/eave 7.9 m, cap 8.3 m) (Overture height 5.25 m reads low for two stories).

## Gaps

BANK/1901 are block-stroke raised letters, not carved serif; stained glass is flat amber (4-material palette), no leading pattern; enclosed stair form from text/rear photo only; anchor unverified. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 90001388 First National Bank of Meeteetse

Independent judge: a separate agent who did not sculpt this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 3.5 | 3.5 | 3.0 | 3.0 | 4.0 | 3.40 | **HELD** |

- Massing/roof 3.5: two-story brick pentagon with canted entry corner,
  parapet and flat roof reads correctly; the parapet barely rises above
  the roof plane and the enclosed north stair block protrudes as an
  unexplained shed-roofed box in the render.
- Openings/bays 3.5: west six windows (3+3) plus north-end entry, canted
  double entry with transom and paired windows above, south arched fixed
  window with paired windows above, and solid east wall are all placed;
  the 1-over-1 sash render as generic four-pane grids and the south
  arched window does not read in the chosen render view.
- Features 3.0: pilasters, corbel ticks, lug sills, soldier-arch ticks
  and BANK/1901 panels are present but crude; a continuous pale cornice
  band is invented where the photos show corbelled brick, and the panels
  are blank pale rectangles rather than raised lettering/date stone.
- Materials/color 3.0: red brick, dark flat roof and sandstone trim are
  right in kind but the brick is dark maroon, the foundation/cornice
  bands are uniform pale stripes, and stained glass is uncoloured.
- Footprint fit 4.0: the model is extruded from the named footprint's
  pentagon ring with the canted corner and rotation as built; the stair
  block sits outside the ring and the anchor remains unverified.

## Evidence checked

Nomination Section 7 text and the 1984/85 nomination photos (front/south
and west side looking northeast, streetscape, rear/side looking
southeast) in the shared Wyoming NPS cache, README.md, sculpt.py, and
render.png. Candidate verified equal to stage 3: `candidate.gltf` and
`rounds/stage-3.gltf` are identical (sha256
ade56bbc4fc4312137174433a40721f20e849d958a6f9dca00fe769da05fc027).

## Identity check

FIRM BY REASSIGNMENT. The NRHP point (-108.85855, 44.15231) is corrupt,
about 1.2 km southeast of the building, so all point-based candidates
scored 0. The model was reassigned to the named "First National Bank
Museum" Overture footprint `018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3` at
1033 Park Ave., Meeteetse — the nomination address, northeast corner of
Park and Warren — whose pentagon with canted entry corner matches the
photos and Section 7. Identity is firm by name, address and plan despite
the corrupt NRHP point.

footprintProblem (single allowed value): `none`

## Largest remaining discrepancy

The street elevations' surface reading: the photos show a corbelled
brick cornice/parapet, projecting-brick pilasters, segmental soldier-
course arches and raised BANK/1901 lettering on a mid-red brick wall,
while the render shows dark maroon walls wrapped in pale foundation and
cornice stripes, blank pale sign rectangles, protruding soldier-arch
ticks, and four-pane windows where every documented sash is 1-over-1.
The canted-corner plan is right; the facade character is not yet.

## Specific fixes for next round

1. Remove the pale continuous cornice band; model the corbelled brick
   cornice and raise the brick parapet clearly above the flat roof, with
   pilasters projecting in brick at the cant and southeast corner.
2. Change all sash to 1-over-1 divisions, keep continuous sandstone lug
   sills under the paired cant/south windows, and make soldier arches
   flush brick courses rather than protruding ticks.
3. Lighten/warm the brick, thin the foundation band to poured concrete
   at grade, and colour the stained-glass half-circle and entry lights.
4. Render/verify from the documented northeast viewpoint so the cant,
   south arched window and west elevation read together as in the
   nomination photos; check the south paired windows sit over the arch.
5. Tuck the enclosed north stair against the alley elevation in wood
   tones so it reads as the documented stair, not a brick shed.

Judge touched only this JUDGE.md; sculpt.py and README.md were not edited.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD would still ship, recorded honestly.

### Evidence actually read/seen

Nomination Section 7 text in the shared Wyoming NPS cache
(`90001388.txt`: 1901 two-story running-bond red brick bank on the NE
corner of Park and Warren, corner entry on a canted facade, poured
concrete foundation, brick parapet above flat gravel/tar roof,
projecting-brick pilasters flanking the entry and at the SE corner,
1-over-1 double-hung fenestration with sandstone lug sills and
segmental soldier-course arches, west six windows plus north-end
entry with stained-glass small lights, paired south/canted second-
story windows with continuous lug sills, south first-story fixed pane
with half-circle stained-glass top in soldier/rowlock brick, raised
"BANK" below and "1901" above the canted paired windows, solid east
wall, enclosed wooden north stair); 1984/85 nomination photo sheet
viewed (`90001388-sheet.jpg`: front/south + west side looking
northeast, streetscape, rear/side looking southeast); README.md;
sculpt.py including `build5()`; and render.png viewed from the
documented looking-northeast viewpoint (west six-window elevation and
north-end entry, canted entry with readable BANK/1901, south arched
window with paired windows over it read together). Candidate verified
equal to stage 5: `candidate.gltf` and `rounds/stage-5.gltf` are
byte-identical (sha256
535b6530861bd32ae9853f1f7c39b2511808eb91a9893f17be22711c4992a47f).

### Identity assessment

FIRM BY REASSIGNMENT, unchanged. The NRHP point (-108.85855,
44.15231) is corrupt, about 1.2 km southeast of the building, so all
point-based candidates scored 0. The model sits on the named "First
National Bank Museum" Overture footprint
`018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3` at 1033 Park Ave., Meeteetse —
the nomination address, northeast corner of Park and Warren — whose
pentagon with canted entry corner matches the photos and Section 7.
Identity is firm by name, address and plan despite the corrupt NRHP
point. Anchor remains unverified.

footprintProblem (single allowed value): `none`

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 3.5 | 4.0 | 3.5 | 3.5 | 4.0 | 3.70 | **PASS** |

- Massing/roof 3.5: two-story brick pentagon with canted entry corner,
  brick parapet now raised to 8.28 m with thin stone coping clearly
  above the 7.55 m flat roof plane, and the enclosed north stair
  tucked against the alley elevation in wood tones; the corbelled
  cornice steps/dentils barely read in the render and the roof plane
  shows as a plain dark inset.
- Openings/bays 4.0: all sash now true 1-over-1 (glass, dark meeting
  rail, no four-pane grids); west six windows (3+3) plus north-end
  entry, canted double entry with transom and paired windows above,
  south arched fixed window with paired windows over it, solid east
  wall, alley windows; soldier-course arches are flush brick strips
  but their joint ticks read as small combs above the windows.
- Features 3.5: raised stone BANK lettering below the canted paired
  windows and 1901 above them (readable in the render, no blank
  panels), projecting-brick pilasters with stepped caps at the cant
  and SE corner, continuous sandstone lug sills under the paired
  cant/south windows, stepped corbelled-brick cornice with dentils;
  lettering is block-stroke pixel form, not carved serif, and the
  south arch outline does not read as soldier/rowlock brick.
- Materials/color 3.5: pale cornice/foundation stripes removed, brick
  lightened/warmed for stage 5, thin dark concrete foundation at
  grade, amber stained glass in the south half-circle, cant transom
  and west entry lights; the brick still renders dark and uniform
  with little running-bond texture, and the stained glass reads flat
  tan-amber with no leading pattern.
- Footprint fit 4.0: extruded from the named footprint's pentagon ring
  with the canted corner and rotation as built; the enclosed stair
  sits outside the ring (as documented) and the anchor is unverified.

Verdict vs bar: mean 3.70 >= 3.5, no category < 3, footprint fit
4.0 >= 3 — **PASS** (was HELD 3.40 at stage 3).

### Largest remaining discrepancy

Facade surface character: the photos show a clearly corbelled brick
cornice/parapet, segmental soldier arches and carved BANK/1901 stone
on textured mid-red running-bond brick, while the render shows dark
uniform brick, a cornice that barely reads, tick-comb arch joints and
pixel-stroke lettering. The plan, fenestration rhythm and lettering
placement now match; the brickwork detail does not yet.

### Regression check vs stage 3

No regression. Every stage-3 fix landed: invented pale cornice band
removed for stepped corbelled brick with raised parapet; four-pane
grids replaced by 1-over-1 sash with continuous lug sills and flush
soldier arches; brick lightened/warmed, foundation thinned, stained
glass coloured; render/verification from the documented northeast
viewpoint with the south paired windows over the arch; north stair
tucked in wood tones. Scores vs stage 3: Massing 3.5→3.5, Openings
3.5→4.0, Features 3.0→3.5, Materials 3.0→3.5, Footprint 4.0→4.0,
Mean 3.40→3.70.

Re-judge touched only this JUDGE.md; sculpt.py and README.md were not edited.
