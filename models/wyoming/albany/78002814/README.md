---
nrhp_ref: '78002814'
name: Union Pacific Athletic Club
state: wyoming
county: Albany
city: Laramie
address: Off U.S. 30 (Gray's Gables Road)
gers_id: 5e006d0e-0af9-4163-8549-3297e82c07b8
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
lon: -105.54745693636364
lat: 41.32099497272728
eave_height_m: 4.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002814
sculpt: sculpt.py
anchor:
  lon: -105.54745693636364
  lat: 41.32099497272728
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000c00000017fd570c0d635ac09e67a2be1ba94440e245bafa0c635ac05ab9179815a944408917fa160c635ac0d736209d15a9444035199f130c635ac0e4d06c6814a944407f61438108635ac09605137f14a94440b401d88008635ac02b97d75b14a94440cce7813408635ac0ead55b5e14a94440ea45483808635ac0785cf9d115a9444020bb664d07635ac08a99d8d715a944402c6920f106635ac048d85cda15a94440cd60e70107635ac05dd438e51ba9444017fd570c0d635ac09e67a2be1ba94440
  bbox:
  - -105.5476714
  - 41.3209338
  - -105.5472987
  - 41.3211638
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 78002814 - Union Pacific Athletic Club

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf` retained exactly as judged and
`rounds/stage-5.gltf`; `candidate.gltf` equals stage 5,
hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`)
and visually compared with the evidence photos. No generic generator, no photo
textures. Index/county README/JUDGE are the coordinator's; not touched.
Status: **PENDING RE-JUDGE** (stage-3 mean 3.20 HELD), publishable false.

Hashes (sha256): candidate = stage-5 `eb823e3c9fc0c5b780d8bc7b95bbd0fac54ff617b4ec0ab1c1d407644bccccdc`;
stage-3 `ad59c78310189789ab53da2c23f96e10ae13c78f2e79b20d2991f33927bb08a0`;
stage-1 `a13a6812a51ea398f5e6d49465d80a8c299e19edc8a27f1a4bd07826fa1bac32`; stage-2 `22c2a60e5a84e050dc5f3d34b835b417c078ced45be499b6bb1cf39663454215`.

## Evidence

Section 7 + Photos PDF viewed (front/south facade colour + B/W, log arch/porch detail, west basement entrance, interior trestle dance hall): 1928 rustic lodgepole/ponderosa log hall (Gray's Gables / Quadra Dangle), rectangular 64x96 ft, faces south; broad-roofed porch 14 ft 9 in wide along the entire south front, steps under a decorative log archway with globed street lights on the support columns, porch railing; massive wooden double doors; centre dance room 63x59 ft under a 25 ft gabled roof on log bridgework trusses, central dark cross-gable triangle on the south roof slope in photos; brick fireplaces/chimneys at east and west ends; log window frames; basement double-door entry by the front arch (small boarded entry shed in photos); natural bare-log colour, reddish-brown shingle roof.

## Match decision / footprintProblem evidence

Accepted top candidate `5e006d0e-0af9-4163-8549-3297e82c07b8` named 'Quadra-Dangle Square Dance Club' v2, point-in-footprint, score 90, 722.4 m2, envelope 31.2x25.4 m vs documented 29.3x19.5 m plus 4.5 m south porch. **footprintProblem: wrong-shape** (single value): the outline traces the south porch/basement-entry projection only across the centre-east (x -13..6.8), so the documented full-width porch is modelled inside the envelope and the main-block/porch split is estimated; the traced projection is modelled as the basement-entry shed. Identity firm by name + point + size. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: main log block, E-W gabled roof, full-width south porch with continued-slope roof, central south cross-gable, basement-entry shed in the traced projection. 2 Openings/features: double doors under log archway with globe lights and steps, log-framed windows all elevations, porch posts/railing, shed board doors. 3 Materials/refinement: horizontal log courses, interlocked corner log ends, concrete foundation band, east/west brick fireplace chimneys. Rendered SE (south front + east end) with `pipeline/manual/render_fit.py` and viewed against photo 1: long low log hall, red-brown roof, dark central triangle, porch/arch/shed read correctly. 5 Judge fix: basement-entry shed shrunk to the small boarded entry adjacent east of the arch (Photos #1/#3, inside the traced projection) with west (#2) and east (#4) basement entrances added on the end walls; east/west chimneys rebuilt as full-height reddish-brown brick fireplace stacks on the end walls with shoulder course and cap, gable windows flanking them; walls lightened to natural bare logs (texture carries the colour), roof/brick separated from dark log accent, denser log coursing, south windows/double doors re-offset out of the south wall and enlarged/pale-glazed so they read under the porch; globed street lights as pale globes with caps on the arch columns; central cross-gable given a dark barge outline, log courses and centre window so it reads as a gable. Re-rendered SE (`render.png`) plus south-front and west-end views and viewed: small shed by the arch, full-height end stacks, legible south fenestration and globes.

## Palette / heights

Stage 5: light natural bare logs, reddish-brown shingle roof and brick end stacks, dark log trim/posts (stages 1-3 retained the darker palette). Eave 4.0 m, ridge 7.8 m (documented 25 ft dance-hall roof); Overture ML height 5.52 m is between the two.

## Gaps / unmodelled

Main-block/porch split inside the envelope estimated (see footprintProblem); north elevation window count undocumented, regular rhythm assumed; interior trestle trusses, lantern fixtures and animal heads not modelled; west/east basement entrances modelled as end-wall doors (exact positions estimated from Photos #2/#4). Pending independent re-judge.

## Judge reviews

# Judge review — 78002814 Union Pacific Athletic Club (stage 3)

Independent judge (did not sculpt this model), 2026-12-30. Very critical
pass against the nomination Section 7 text and Photos PDF captions/views
(NPS PDFs linked in README), README, `sculpt.py` and `render.png`
(southeast view: south front + east end). Pass bar: mean >= 3.5, no
category < 3, footprint fit >= 3. Ship-everything rule: HELD means below
the bar and needing another fix round, not withheld. Judge touched only
this JUDGE.md; `sculpt.py`/README not edited. No Overpass used.

Candidate verification: `candidate.gltf` == `rounds/stage-3.gltf`,
byte-identical (`cmp` clean), sha256
`ad59c78310189789ab53da2c23f96e10ae13c78f2e79b20d2991f33927bb08a0`,
matching the README hashes. README completeness: front matter complete
(ref/name/city/address/GERS/status/held reason/footprint problem/
lon-lat/heights/materials links/anchor with WKB + bbox/quality pending/
publishable false) and body carries Evidence, Match decision, Stages,
Palette/heights and Gaps. Minor gap: the west and east basement
entrances (Photos #2/#4) are named in Evidence but not listed in Gaps as
unmodelled/merged into the single entry shed; anchor `verified: false`
and quality `pending` are correct pre-judge states for the coordinator
to update.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.5 | 3.0 | 3.0 | **3.20** | **HELD** |

## Evidence / identity / footprintProblem

Evidence: 1928 rustic lodgepole/ponderosa log hall (Gray's Gables /
Quadra Dangle), rectangular 64x96 ft facing south to Gray's Gables Road;
broad-roofed porch 14 ft 9 in wide along the entire south front, steps
under a decorative log archway with globed street lights on the support
columns, porch railing; massive wooden double doors; centre dance room
63x59 ft under a 25 ft gabled roof on log bridgework trusses; huge brick
fireplaces/chimneys at the east and west end walls; log window frames;
basement double-door entry adjacent to the front arch, plus separate
west and east basement entrances in the photos; natural bare-log colour
preserved. Render shows the long low log block, full-width south porch
with posts/railing, archway with pale globes and steps, central dark
cross-gable triangle on the south roof slope, and the boarded
basement-entry shed in the traced south projection.

Identity: FIRM. Matched footprint `5e006d0e-0af9-4163-8549-3297e82c07b8`
named 'Quadra-Dangle Square Dance Club', point-in-footprint, envelope
31.2x25.4 m against the documented 29.3x19.5 m plus south porch — name,
point and size converge; no identity doubt. Anchor is the footprint ring
vertex-mean, never the NRHP point (verified flag still false).

footprintProblem: `wrong-shape` (single value, as assigned). The outline
traces the south porch/basement-entry projection only across the
centre (local x about -13..6.8, dropping to y about -6.6), so the
documented full-width porch is modelled inside the envelope and the
main-block/porch split is estimated. The model stays essentially inside
the envelope (porch roof edge marginally over the east south edge),
which earns footprint fit 3.0, not higher: the split and the shed's
exact extent inside the traced projection are unverifiable from the
outline alone.

## Largest remaining discrepancy

The south front reads too dark and too roof-dominated, and its two
identity features are mis-scaled: the basement-entry shed is a large
solid near-black block (7 m wide) interrupting the porch east of the
arch, where the photos show a small boarded entry beside the arch with
separate west/east basement entrances; and the "huge brick fireplace
and chimney" stacks that stretch the entire height of the east and west
end walls render as two small dark ridge stubs inset from the ends, in
dark accent material rather than brick. South windows and the massive
double doors are present in code but barely legible in porch shadow, so
the log hall's fenestration does not read at render distance.

## Regression / detail check

Stage 3 adds horizontal log courses, interlocked corner log ends,
concrete foundation band and the two chimneys over stage 2 openings; no
geometry regression seen, windows stay regular rectangles, and the
cross-gable triangle, arch, globes, railing and steps survive from
earlier stages. North elevation window count remains an assumed regular
rhythm, honestly labelled undocumented in the README. Interior trestle
trusses/lanterns/animal heads are documented omissions, not scored
against the exterior.

## Specific fixes for next round

1. Shrink/reposition the basement-entry shed to the small boarded entry
   adjacent to the arch shown in Photos #1/#3, and add or explicitly
   document the west (#2) and east (#4) basement entrances; stop the
   shed reading as a solid block across the porch.
2. Rebuild the east/west chimneys as full-height brick fireplace stacks
   on the end walls at photo scale/material, not dark ridge stubs.
3. Lighten the wall palette toward natural bare logs and make the log
   coursing, south windows and double doors legible under the porch;
   keep the reddish-brown roof but separate it from wall tone.
4. Make the globed street lights read as globes on the arch columns and
   check the central cross-gable triangle against Photo #1 so it reads
   as a gable, not a flat dark inset.
5. Re-render from the Photo #1 south-front viewpoint (and a west-end
   view) after fixes; list the basement entrances in README Gaps if any
   remain unmodelled.

## Re-judge — stage 5 (independent)

Independent re-judge (did not sculpt this model), 2026-12-31. Audit first:
`candidate.gltf` == `rounds/stage-5.gltf`, sha256
`eb823e3c9fc0c5b780d8bc7b95bbd0fac54ff617b4ec0ab1c1d407644bccccdc`,
matching the README hash; stage 3 retained at
`ad59c78310189789ab53da2c23f96e10ae13c78f2e79b20d2991f33927bb08a0`.
Re-read Section 7 and viewed the Photos PDF (south-front colour view)
sequentially from NPS (paced, no Overpass), against README and
`render.png` (southeast view). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Ship-everything rule: HELD means below the bar and
needing another fix round, not withheld. Judge touched only this
JUDGE.md append.

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.5 | 3.5 | 3.0 | **3.30** | **HELD** |

### Evidence / identity / footprintProblem

Evidence: Section 7 — rectangular 64x96 ft rustic lodgepole/ponderosa
log hall facing south, broad-roofed porch 14 ft 9 in wide along the
entire south front reached by steps under a decorative log archway with
globed street lights on the support columns, massive wooden double
doors, centre dance room 63x59 ft under a 25 ft gabled roof, huge brick
fireplace/chimney stretching the entire height of the west wall and a
great brick fireplace on the east wall, log window frames, natural bare
logs, basement double-door entry adjacent to the front arch plus log
entryways on the east and west entrances. Photo #1 shows the long low
hall, pale reddish shingle roof, a very wide dark central cross-gable
triangle on the south slope, porch/arch/globes and the small boarded
basement entry. Stage 5 fixes verified in render: shed shrunk to a
small entry by the arch, east chimney rebuilt as a full-height
reddish-brown brick stack on the end wall, walls lightened, globes and
cross-gable window present, east-end windows legible.

Identity: FIRM. Footprint `5e006d0e-0af9-4163-8549-3297e82c07b8` named
'Quadra-Dangle Square Dance Club', point-in-footprint, envelope
31.2x25.4 m vs documented 29.3x19.5 m plus south porch; name, point and
size converge. Anchor is the footprint ring vertex-mean, never the NRHP
point.

footprintProblem: `wrong-shape` (single allowed value, as assigned).
The outline traces the south porch/basement-entry projection only
across the centre-east, so the documented full-width porch is modelled
inside the envelope and the main-block/porch split remains estimated;
that unverifiable split caps footprint fit at 3.0.

### Largest remaining discrepancy

The south front still does not read at render distance: south windows
and the massive double doors remain lost in porch shadow, and the
central cross-gable is modelled as a small dark triangle with a centre
window where Photo #1 shows a much wider dark gable recess spanning
roughly a third of the roof width. The roof remains saturated
red-brown and roof-dominated against the photo's paler shingle, and
the west stack reads only as a ridge stub from this viewpoint.

### Regression / detail check

No regression vs stage 3: full-width porch, posts/railing, arch,
globes, steps, log coursing and corner ends survive; windows stay
regular rectangles; shed and chimneys improved as directed. North
window rhythm remains an honestly labelled estimate; interior trestle
trusses/lanterns/animal heads remain documented omissions. Next round:
widen/deepen the central cross-gable to photo scale, make south
fenestration and double doors legible under the porch (paler glazing /
stronger log frames), and pale the roof toward the photographed
shingle tone.
