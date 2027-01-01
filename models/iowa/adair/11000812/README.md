---
nrhp_ref: '11000812'
name: Hotel Greenfield
state: iowa
county: Adair
city: Greenfield
address: 110 E. Iowa St.
gers_id: c1c2e5c0-d41c-4670-88b4-3a37bb79aae0
status: held
held_reason: "HELD independent re-judge (stage 5) mean 3.3, footprint fit 2.0 too-big: modelled in east portion of merged block footprint c1c2e5c0 (Warren/newspaper/hotel), party-wall split estimated, wing east wall overhangs footprint's stepped SE edge by ~4.4 m; coordinator merge/split required at refinalize"
lon: -94.4575083
lat: 41.3048008
eave_height_m: 11.0
total_height_m: 11.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000812
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "HELD independent re-judge (stage 5) mean 3.3, footprint fit 2.0 too-big: merged block c1c2e5c0, estimated party-wall split, wing east wall overhangs stepped SE footprint edge by ~4.4 m; coordinator merge/split required at refinalize"
  review_status: independent re-judge 2027-01-01 stage 5 (agent b2e73a56-35c4-4b25-904e-946575aeeb8e); prior independent judge 2027-01-01 (agent 96d95eac-7a2b-496d-943f-b84c066ceda0)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.4575083
  lat: 41.3048008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000bf3d74e6439d57c06678fd9309a744406a8995d1489d57c060730e9e09a744405247c7d5489d57c045c82f7205a74440e0b3bffd4a9d57c0c245387705a744409ef243004b9d57c07039a80e03a7444081dfd0a5499d57c0b1fa230c03a74440ab5e7ea7499d57c094b99e8d01a74440ab3308bd489d57c0d67a1a8b01a7444034d2f7bf489d57c0cb06e3f1fea6444030ae02c6449d57c0fb8a7fe9fea644407e9065c1449d57c03a6865b103a74440071be8eb439d57c010e9b7af03a74440bf3d74e6439d57c06678fd9309a74440
publishable: false
---

# 11000812 - Hotel Greenfield

Bespoke hand-sculpted `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5 exactly, byte-identical
to `rounds/stage-5.gltf`). Rounds: `stage-1.gltf` massing,
`stage-2.gltf` +openings/features, `stage-3.gltf` +materials/refinement,
`stage-5.gltf` judge fixes 2-6 (candidate). Regular rectangular windows proud of walls throughout,
wall `baseColorFactor` set. No procedural generator, no photo textures.
Index/county README not touched (coordinator's; only this directory +
NPS cache). Status **HELD**, publishable false.

## Evidence (quoted)

NPS nomination Text PDF fetched to cache and read (Sec. 7 + embedded
Photos 1-5 viewed); separate Photos PDF is **not digitized** (returns a
150x90 placeholder PNG, labelled honestly). No Mapillary needed.

- "The Hotel Greenfield is a three-story brick building that is located
  just off the east side of the town square in Greenfield... The
  building fronts north on East Iowa Street."
- "Between these two buildings, along with a narrow alleyway, is the
  local newspaper building... That building stands next to the hotel,
  to the west."
- "The core two-story [sic] building footprint is L-shaped... An east
  end wing forms the 'L'."
- "The building facade is symmetrically laid out with a centered
  entryway with a projecting gable-roofed vestibule... Two round
  limestone columns... support an open gable with returned eaves."
- "The parapet base, across the facade and the east sidewall, is
  covered with a richly ornamental glazed cream-colored brick, which
  imparts an entablature effect... Diamond-shaped brick inserts...
  above and between the ground level windows."
- "There are six segmental arched windows on the north primary facade...
  The east facade front (north end) contains four of these ground level
  windows... seven windows per floor on the north facade, and eight on
  the east facade... Two of the windows on each level of the east facade
  are slightly shorter and mark the location of bathrooms."
- "The rear (south) wall of the east wing has an interrupted parapet
  wall. There is a rear chimney... Three bays of windows are centered
  between blank sidewalls... A metal fire escape is located north of
  center... The west wall proper has no fenestration due to the
  pre-existing presence of the two-story building on that side. A
  substantial single-story shed-roof metal building lounge addition
  infills most of the area behind the core building."
- Legal: "The east 82 feet of Lot 1, Block 18, Original Town of
  Greenfield." Materials: foundation/walls brick, roof asphalt;
  Classical Revival. Photos 1-2 confirm dark brick, cream frieze,
  columned vestibule, newspaper building adjoining west; Photo 4 east
  elevation + rear sheds; Photo 5 rear chimneys/interrupted parapet.

## Match decision / footprint_problem

footprint_problem: **too-big** (single vocabulary value; never unchecked).

Index match GERS `267e9160-3d8f-49e2-b3f7-1862d54c1335` **rejected as
wrong-building**: it is named "Greenfield Oil Co." in Overture, height
4.6 m (one story), at the erroneous NRHP point ~650 m NE of the square,
whereas the nomination places the three-story hotel at 110 E. Iowa St.
just east of the square, east of the newspaper building (108 E. Iowa)
and the Warren Opera House. **Reassigned** to merged block footprint
`c1c2e5c0-d41c-4670-88b4-3a37bb79aae0` v2 (already carrying Warren
79000880 + newspaper 10001203) and modelled in its east portion:
L-plan core along the north frontage + east wing extending south.
That footprint also covers the neighbours, hence **too-big**;
coordinator merge/index update required (hotel ref joins the shared
GERS group; 267e9160 entry to be retired). FOOTPRINTS in sculpt.py
carries gersId/version/outline; anchor is the footprint ring
vertex-mean (-94.4575083, 41.3048008), never the NRHP point. Exact
party-wall split vs the newspaper building is estimated from the
82-ft lot and photo proportions.

## Stages

1. Massing: L-plan core + east wing (3 stories, parapet height),
   sloped flat roof, gable vestibule, rear lounge/shed additions.
2. Openings/features: north 6 ground + 7/floor upper, east 4 ground
   front + 8/floor upper (2 shorter bathroom windows), south wing
   3 bays, fenestrated south-core/west-wing walls, blank west party
   wall, fire escape, limestone columns, steps, two chimneys.
3. Materials/refinement: cream glazed-brick parapet frieze, denticulated
   belt course, water table, diamond inserts, sign band, storey band,
   dark brick `baseColorFactor`. Candidate = stage 3.

## Palette / heights

Dark rough-textured brick, cream trim/frieze, dark asphalt roof/glass.
Eave/frieze top 11.0 m, brick parapet/total 11.55 m (stage 5) (photo proportion; no dimensions in
nomination), chimneys to ~12.5 m.

## Gaps

- Merged footprint too-big; east-portion placement and party-wall split
  estimated; segmental arches modelled as regular rectangular windows
  with fanlight transoms (strip-built, proud of walls).
- Stage-5 independent re-judge done (below); still HELD on footprint
  fit / mean until the coordinator resolves the shared GERS group.

## Same-agent second pass (2027-01-01, not independent)

Scores massing/roof 3.5, openings/bays 3.5, features 3.0,
materials/color 3.0, footprint fit 2.0; mean 3.0. Verdict HELD (pass
bar mean>=3.5, no category <3, footprint>=3). Largest discrepancy:
merged footprint too-big / estimated split, not the building form.
Regression/detail: regular window rhythm checked in render vs Photos
1/2/4, no irregular overlapping openings; vestibule columns, cream
frieze, chimneys and fire escape present. Full text in `JUDGE.md`.

## Independent Judge

Independent judge 2027-01-01 (agent 96d95eac-7a2b-496d-943f-b84c066ceda0),
separate from sculptor. Evidence: NPS nomination Text PDF from cache
(Section 7 read; Photos 1-5 embedded in Text viewed; separate Photos PDF
not digitized), fresh render of `candidate.gltf` (no render was present).
Candidate verified = last stage: `candidate.gltf` md5
`a054641d85775b16cf8749dc7815d2f8`, byte-identical to
`rounds/stage-3.gltf`. Geometry not changed by judging.

Scores: massing/roof 3.5, openings/bays 3.5, features 3.0,
materials/color 3.0, footprint fit 2.0; **mean 3.0. Verdict: HELD**
(pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint
fit and mean both fail). Status held, publishable false,
footprint_problem **too-big**. Ships with quality noted per skill.

- Massing/roof 3.5: three-story L-plan core + east wing, sloped flat
  roof, parapet, projecting gable vestibule, rear lounge/shed additions
  and both chimneys match Section 7 and Photos 1/4/5. But the cream
  frieze is the topmost band (10.55-11.2 m); photos show a substantial
  brick parapet above the frieze ("parapet base ... covered with ...
  cream-colored brick"), so the parapet cap is missing/short.
- Openings/bays 3.5: counts and rhythm are right and regular — north
  6 ground + 7/floor upper, east 4 ground front + 8/floor upper with
  two shorter bathroom windows per level, south wing 3 bays, rear walls
  fenestrated, west party wall blank; no irregular/overlapping-window
  regression. Deductions: segmental-arch ground windows and round-arch
  rear openings are plain rectangles, ground-window fanlight transoms
  are absent, and the wide pale surrounds read as applied trim rather
  than the brick rowlock surrounds/sills described.
- Features 3.0: limestone columns, cream frieze, belt course, water
  table, sign band, fire-escape platforms and chimneys are present.
  But the vestibule is a solid enclosed box with the columns embedded
  in its front corners and a duplicate door on the facade behind it,
  not the open gable porch on two round columns in Photo 3; diamond
  inserts are axis-aligned squares, not diamonds; the belt course is a
  plain strip, not denticulated; fire escape has platforms/rails but
  no stairs or access doors.
- Materials/color 3.0: dark brick `baseColorFactor`, cream trim/frieze
  and dark asphalt roof/glass are the right palette. Trim is uniformly
  stark cream — including the water table, which is raised brick — and
  lounge/shed walls are flat roof-grey boxes, so polychromatic brick
  character is only approximated.
- Footprint fit 2.0 (too-big): reassignment off the wrong-building
  index GERS to merged block `c1c2e5c0-d41c-4670-88b4-3a37bb79aae0`
  is correct in identity, and north/east walls sit on the footprint's
  north/east edges. But that footprint also covers the Warren Opera
  House and newspaper building west, the west party-wall split
  (model width 20 m vs the 82-ft lot) is estimated, and the wing's
  east wall (u=20) overhangs the footprint's stepped southeast edge
  (x~15.6 m south of the core) by ~4.4 m. Largest discrepancy is the
  footprint, not the building form.

Stage-5 fixes (numbered, in priority order):

1. Coordinator footprint resolution first: split/merge the shared
   GERS group in the index and verify the wing east wall against the
   footprint's stepped SE edge and the party-wall split against the
   82-ft lot; re-root the model if the split moves. Held until
   footprint fit >= 3 — sculpting alone cannot clear this.
2. Add the brick parapet band above the cream frieze on north/east
   (raise total height accordingly), keeping third-floor lintels
   immediately below the frieze.
3. Rebuild the vestibule as an open porch: remove solid enclosing
   walls and the duplicate facade door, two free round limestone
   columns supporting the open gable with returned eaves, one double
   door with fanlight transom.
4. Give ground north/east windows segmental arches + fanlight
   transoms and rear openings round-arch caps, keeping the regular
   bay rhythm; narrow surrounds toward brick rowlock proportions.
5. Rotate diamond inserts 45 degrees, denticulate the belt course,
   and make the water table raised brick rather than cream trim.
6. Complete the fire escape (stairs/diagonals, upper-floor access
   doors on the west wing wall) and give lounge/shed additions metal
   shed character instead of flat grey boxes.

## Stage 5 fix round (2027-01-01)

Addressing independent judge fixes 2-6 (fix 1, coordinator footprint
split/merge of shared GERS c1c2e5c0-d41c-4670-88b4-3a37bb79aae0, is the
coordinator's; FOOTPRINTS and east-portion placement unchanged,
footprint_problem remains the single value **too-big**). No new verdict
here; independent re-judge follows.

- Brick parapet band (11.0-11.55 m) added above the cream glazed-brick
  frieze, which now sits at the parapet base (10.45-11.0 m) on north
  and east; third-floor lintels remain immediately below the frieze.
  Eave/frieze top 11.0 m, total height 11.55 m.
- Vestibule rebuilt as an open porch: solid enclosing walls and the
  duplicate front door removed; two free round limestone columns with
  capitals support front/side beams and the open gable with returned
  eaves; sole double door with fanlight transom on the facade behind.
- Ground north/east windows given stepped segmental-arch caps and
  fanlight transom rails/verticals; rear (south core, south wing, west
  wing) openings given stepped round-arch caps. All arch caps are
  regular rectangular boxes; bay rhythm unchanged, no bowtie windows.
  Surrounds narrowed toward brick rowlock proportions.
- Diamond inserts rotated 45 degrees (true diamonds, north + east
  front); belt course now individual dentils under a cap strip; water
  table is raised brick (wall material, projecting cap course), not
  cream trim.
- Fire escape completed: stepped stair lower platform to ground,
  stair between platforms, and access doors on the west wing wall at
  both platform levels (replacing the v=0 upper window bay).
- Lounge and shed additions are now dark metal-clad (accent walls)
  with standing seams and their own windows/doors, not flat grey boxes.
- Wall `baseColorFactor` retained (dark brick 0.40/0.23/0.17); clean
  standalone `sculpt.py` (no args) writes `candidate.gltf`,
  byte-identical to `rounds/stage-5.gltf`; fresh `render.png` checked.

## Independent Re-Judge

Independent re-judge 2027-01-01 (agent
b2e73a56-35c4-4b25-904e-946575aeeb8e), separate from sculptor and from
the prior judge. Evidence: NPS nomination Text PDF from cache
(`hidden_files/iowa-2026-12-31/nps-cache/11000812-text.pdf`, Section 7
read; embedded Photos 1-3 viewed — north facade, entry vestibule
detail; separate Photos PDF not digitized, as recorded above), fresh
render of `candidate.gltf` with `pipeline/render_gltf_png.py` compared
against the nomination/photos, plus the on-disk `render.png` (stage 5,
current). Candidate verified = last stage: `candidate.gltf` md5
`d437aff2b7a1383aaaabfcabb446c5c1`, byte-identical to
`rounds/stage-5.gltf`. Geometry not changed by judging; only this
README touched (index/county/shared-GERS merge is the coordinator's at
refinalize).

Scores: massing/roof 4.0, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 2.0; **mean 3.3. Verdict: HELD**
(pass bar mean >= 3.5, no category < 3, footprint fit >= 3; mean and
footprint fit fail, no category below 3 besides footprint). Status
held, publishable false, footprint_problem **too-big** (single
vocabulary value). Ships with quality noted per skill. Stage-5 fixes
2-6 from the prior judge are genuinely in the geometry and improve
every non-footprint category; fix 1 (footprint) is unchanged and still
gates.

- Massing/roof 4.0: three-story L-plan core + east wing, sloped flat
  roof, projecting gable vestibule, rear lounge/shed additions and
  both chimneys match Section 7 and Photos 1-3. The brick parapet band
  (11.0-11.55 m) now stands above the cream frieze at the parapet base
  on north/east, as in the photos, with third-floor lintels immediately
  below the frieze. Deductions: parapet band runs uniformly around
  core/wing rather than the interrupted rear parapet with downspout
  break described for the south wing wall, and lounge/shed addition
  proportions remain estimated.
- Openings/bays 3.5: counts and regular rhythm retained — north 6
  ground + 7/floor upper, east 4 ground front + 8/floor upper with two
  shorter bathroom windows per level, south wing 3 bays, rear walls
  fenestrated, west party wall blank. Ground north/east windows now
  carry stepped segmental-arch caps and fanlight transoms, rear
  openings stepped round-arch caps, surrounds narrowed. Deductions:
  arches are stepped rectangles, not true segmental/round profiles
  (photos show near-semicircular ground arches); surrounds/sills are
  still cream trim rather than brick rowlock; upper windows keep a
  centre mullion where the nomination specifies 1/1 double-hung sash;
  the converted north dining-room door (Photo 2/3) is not modelled.
- Features 3.5: vestibule is now an open porch — two free round
  limestone columns with capitals, front/side beams, returned eaves,
  sole double door with fanlight behind — matching Photo 3; diamond
  inserts are true 45-degree diamonds; belt course is individual
  dentils under a cap; fire escape has both stairs and access doors at
  both platform levels; chimneys, sign band and steps present.
  Deductions: sign band is blank (no HOTEL lettering), no porch/step
  railings, no rear downspout, porch gable infill plain.
- Materials/color 3.5: dark brick `baseColorFactor`, cream
  frieze/trim, dark asphalt roof/glass; water table is now raised
  brick with projecting cap, parapet brick, lounge/shed additions
  dark metal-clad with standing seams and their own openings instead
  of flat grey boxes. Deductions: trim remains uniformly stark cream
  and the polychromatic brick character is only approximated; glass
  and metal cladding share one near-black accent.
- Footprint fit 2.0 (too-big): unchanged by stage 5, by design.
  Identity reassignment to merged block
  `c1c2e5c0-d41c-4670-88b4-3a37bb79aae0` (shared with Warren
  Opera House + newspaper building) remains correct, north/east walls
  on the footprint's north/east edges, but the footprint also covers
  the neighbours, the west party-wall split (model width 20 m vs the
  82-ft lot) is estimated, and the wing east wall still overhangs the
  footprint's stepped southeast edge by ~4.4 m. This is the largest
  discrepancy and the gating one; sculpting alone cannot clear it.

Regression/detail pass: window/opening regularity and bay rhythm
checked in the fresh render against Photos 1-2 — no irregular or
overlapping openings, arch caps/fanlights/dentils/diamonds are regular
repeated elements, no complexity added without evidence, no
silhouette-detail errors (columns vs enclosed box, parapet vs frieze
order, chimneys all correct). No regression from stage 3.

Next-round fixes (numbered, in priority order):

1. Coordinator footprint resolution at refinalize: split/merge the
   shared GERS group in the index, verify wing east wall against the
   stepped SE edge and party-wall split against the 82-ft lot, re-root
   if the split moves. Held until footprint fit >= 3.
2. True arch profiles (near-semicircular ground arches per photos) and
   brick rowlock surrounds/sills in place of cream trim; drop centre
   mullions on upper 1/1 sash; add the converted north dining door.
3. Interrupted south-wing parapet with rear chimney/downspout break;
   HOTEL sign lettering, porch/step railings.
4. Tone trim toward glazed cream brick and separate glass from metal
   cladding colors for the polychromatic character.
