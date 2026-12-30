---
nrhp_ref: '83004305'
name: South Superior Union Hall
state: wyoming
county: Sweetwater
city: South Superior
address: Main and Bridge Sts.
gers_id: c4dcf4b5-09d5-4a54-b1be-6bc2366d056a
status: finished
held_reason: null
lon: -108.968149625
lat: 41.76228615
eave_height_m: 9.4
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004305
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
footprint_problem: none (judge) — exact name + parallelogram form; NRHP point 21.3
  m off building at Main/Bridge corner. Plan taper modelled as-is, footprint unchanged
  in stage 5.
anchor:
  lon: -108.968149625
  lat: 41.76228615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000009a8a9ea5f53d5bc066acec7195e14440b7cb2324f73d5bc084c5973f95e14440040aab67f73d5bc016acccef8fe1444024a2f375f43d5bc033c577bd8fe144409a8a9ea5f53d5bc066acec7195e14440
  bbox:
  - -108.9682254
  - 41.7621991
  - -108.9680457
  - 41.7623732
publishable: true
---

# 83004305 - South Superior Union Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself;
clean final script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf`
(judge fix round); candidate hash equals stage 5 (verified). Rendered with `pipeline/manual/render_fit.py` from the nomination
photo viewpoint (`render.png`) and visually compared. No generic generator, no photo textures.
Index/county README/JUDGE are the coordinator's; not touched here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Evidence: Section 7 read; Photos viewed (SW front+side, NE rear, SE side/rear, west front
detail). 1921 parallelogrammatic large two-storey flat-roof hall, red brick common bond
primary (west) facade, buff brick sides/back, stepped side walls, poured-concrete foundation,
attic storey with eight small square windows, large pressed-metal "UMWA" ornament on brick
parapet, enlarged stone cornice below attic, brick panels/corbelling, four brick pilasters
with capitals/bases, central recessed segmental-arch doorway with radiating voussoirs + stone
keystone, "Union Hall" above entry, 1950s first-storey alterations/infill.
Match: exact-name candidate 21.3 m from NRHP point (point sits off the building at the
Main/Bridge corner); footprint is the named parallelogram/trapezoid 18.0 m west front,
15.3 m south side, 20.3 m east rear diagonal, 7.8 m north side, 210.7 m2. Identity strong
by exact name + parallelogram form; plan taper modelled as-is.

NPS Text + Photos PDFs fetched cache-first (were missing) sequentially into the shared Wyoming
NPS cache; Section 7 read and photos viewed as contact sheets. No Mapillary/substitute photos used.

## Match decision / footprintProblem

none-identity — exact name + parallelogram form; NRHP point 21.3 m off building at Main/Bridge corner. Plan taper (18.0/15.3/20.3/7.8 m sides) modelled as-is.

Chosen GERS `c4dcf4b5-09d5-4a54-b1be-6bc2366d056a` version 1 (Overture 2026-12-16.0), anchor =
footprint-ring vertex-mean (-108.968149625, 41.76228615), never the NRHP point. Anchor unverified.

## Stages

1. Massing/roof rooted in the Overture footprint.
2. Openings/features from nomination text + photos.
3. Materials/refinement: bands/cornices/ornament/chimneys as specified in `sculpt.py`.
   Candidate was stage 3 at the judge gate.
4. Judge gate: independent judge scored stage 3 unchanged — HELD, mean 3.3 (massing 3.5, openings 3.5, features 2.5, materials 3.0, footprint 4.0).
5. Fix round addressing the judge's largest discrepancy (below). Candidate = stage 5,
   PENDING-REJUDGE; footprint(s) unchanged.

## Palette / heights

Red brick west front (brick texture, WALL 0.55/0.26/0.20 in glTF; render texture reads pale), buff brick sides/back (trim overlay), dark glazing, grey flat roof.
Two storeys + attic parapet: ground 3.8 m, upper to 7.6 m, attic/parapet to 10.9 m, from nomination and facade/side photos.

## Gaps

- UMWA/Union Hall lettering represented by ornament panel/disc + sign band, no text geometry; 1950s infill simplified; fire escape is platform+rail only.
- Heights are proportion-derived where the nomination gives no dimension; re-judge to verify.

## Stage 4 judge (HELD, mean 3.3) / Stage 5 fix — PENDING-REJUDGE

Scores: massing 3.5, openings 3.5, features 2.5, materials 3.0, footprint 4.0; mean 3.3, verdict HELD (pass bar mean >= 3.5, no category
< 3, footprint >= 3 not met). Ship-everything: ships held with quality noted.

Stage 5 fixes: Black disc replaced with a light pressed-metal UMWA panel with dark block-letter relief centred on the parapet, and a light UNION HALL sign panel with letter relief above the entry. Entry modelled as a recessed segmental arch with radiating voussoir blocks, stone keystone and paired doors with glazed uppers. Pilasters deepened with capitals/necking/bases rising to the cornice (attic windows clear), brick panel relief and a corbel row added between bays, enlarged stone cornice deepened, eight attic windows enlarged, stepped side-wall copings added south and north, red-front vs buff-side contrast strengthened (darker red wall; buff trim overlay on sides/back), fire escape given a stepped stair flight.

Regression/detail check: opening regularity and bay rhythm checked against the
nomination/photos (no irregular overlapping openings introduced); silhouette
details (signage/lettering, chimneys, dormers, crenellation/ornament) verified
against Section 7 and the cached photos; complexity added only where evidenced.
Embedded FOOTPRINTS unchanged. Rendered from the nomination photo viewpoint
(`render.png`) and visually compared with the cached photo sheet.

Remaining gaps: Lettering is block-letter relief, not pressed-metal type; 1950s infill simplified to panelled bays; side-wall stepping is coping-level, the prism walls themselves remain full height; buff sides are a trim overlay (single wall material).

## Judge reviews

# 83004305 South Superior Union Hall — Stage 3 Judge

Independent judge (not the sculptor), stage-4 gate scoring stage 3 unchanged.
`candidate.gltf` verified byte-identical to `rounds/stage-3.gltf`
(sha256 34ff79d3b55308d6b354a6b98d58388d51bc0b180bc3296060338b2f7954f4cf).
Ship-everything/honest-quality rules apply: this ships held, with scores recorded.

## Evidence summary
Section 7 and cached photos (SW front+side, NE rear, SE side/rear, west front
detail). 1921 parallelogrammatic large two-storey flat-roof hall; red brick
common bond on the primary west facade, buff brick sides/back, stepped side
walls, poured-concrete foundation, attic storey with eight small square windows,
large pressed-metal "UMWA" ornament on the brick parapet, enlarged stone cornice
below the attic, brick panels/corbelling, four brick pilasters with capitals and
bases, central recessed segmental-arch doorway with radiating voussoirs and stone
keystone, "Union Hall" above the entry, and 1950s first-storey alterations.
Render/`sculpt.py` checked: WALL is red brick [0.55,0.26,0.20], so the pale front
in the render is largely brick-texture/shading artifact; however the buff
side/back overlay is coded `trim`, so the delivered contrast (pale front, tan
side) still inverts the photographed red-front/buff-side read.

Identity flag: correct — exact name plus the distinctive parallelogram/trapezoid
plan (18.0 m west front tapering to a 7.8 m north side) converge, despite the
NRHP point sitting 21.3 m off the building at the Main/Bridge corner.

footprintProblem: none

## Scores
| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 4.0 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: mean 3.3 < 3.5 and Features 2.5 < 3, although footprint
4.0 >= 3 — bar not met.

## Largest discrepancy
The defining front ornament is wrong in kind: the large pressed-metal "UMWA"
parapet ornament and the "Union Hall" entry sign are represented by a black disc
on a trim panel and a blank sign band. In the photos these are lettered,
light-toned ornaments; a dark disc reads as a round window and loses the
building's identity.

## Other discrepancies
- Central entry is a solid black arch: no recess depth, radiating voussoirs,
  stone keystone, or paired doors as photographed.
- Pilasters are thin applied strips with small slab capitals/bases; brick panels
  and corbelling are essentially absent, and the enlarged stone cornice below
  the attic is a thin band.
- Attic storey/parapet reads tall and plain; eight small square windows are
  coded but barely legible, and stepped side walls are reduced to a stepped
  parapet strip on the south side only.
- Red-front versus buff-side material contrast is inverted/weak in the render
  (see artifact note above); ground-floor 1950s infill/storefront bays and the
  east fire escape (platform and rail only) are simplified.

## Fixes
- Replace the black disc with a light pressed-metal UMWA panel (lettering or
  letter-like relief) centred on the parapet, and give the entry sign band a
  readable "Union Hall" panel treatment.
- Model the entry as a recessed segmental arch with voussoir ring, keystone and
  double doors; deepen pilasters with proper capitals/bases and add brick
  panel/corbel relief between bays.
- Strengthen material contrast so the west front reads red brick against buff
  sides/back in the render, step the side walls themselves, and make the eight
  attic windows and stone cornice legible.

## Re-judge (stage 5)

Independent critical re-judge (did not sculpt or fix this model). Read README,
stage-3 JUDGE, `sculpt.py` and `render.png` against the cached nomination
evidence summarised there; no new NPS fetch was needed.
`candidate.gltf` verified byte-identical to `rounds/stage-5.gltf`
(sha256 73af4ec1d3d2a1b3fa11476df3ddae2e82f04e53355a03c660e6b383ddcd925d).

Identity: correct — exact name plus the distinctive parallelogram/trapezoid
plan converge, despite the NRHP point sitting 21.3 m off the building. The
render is unmistakably the Union Hall: red west front, UMWA parapet panel,
UNION HALL sign over the arched entry, eight attic windows.

footprintProblem: none

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 4.0 |
| Features | 4.0 |
| Materials | 3.5 |
| Footprint | 4.0 |
| Mean | 3.8 |

Verdict: PASS

Pass-bar assessment: mean 3.8 >= 3.5, no category < 3, and footprint 4.0 >= 3
— bar met comfortably.

## Largest remaining discrepancy

Side-wall stepping is still coping-level only: stepped copings were added
south and north, but the prism walls themselves remain full height, so the
stepped side walls of the nomination do not read in the side elevation.
Secondary: buff sides/back are a flat trim overlay over a single wall
material (contrast now correct in direction, but no buff-brick texture),
brick panel/corbel relief is subtle, 1950s first-storey infill is simplified
to panelled/glazed bays, and lettering is block-letter relief rather than
pressed-metal type.

Improved/regressed per fix:
- UMWA black disc to light pressed-metal panel with letter relief, UNION
  HALL sign panel: improved decisively — both read clearly in the render and
  restore the building's identity; no regression.
- Recessed segmental-arch entry with radiating voussoirs, keystone, paired
  doors: improved — arch, light voussoir ring and doors all legible.
- Deepened pilasters with capitals/bases, brick panels, corbel row, enlarged
  stone cornice, enlarged eight attic windows: improved — pilaster bays and
  cornice read, attic windows clear of pilasters.
- Red-front/buff-side contrast: improved — render now shows red west front
  against buff side, correcting the stage-3 inversion.
- Stepped side copings and fire-escape stair flight: partly improved —
  copings present, wall stepping itself still absent (see above).

Regression/detail check: opening regularity and bay rhythm are regular (two
upper windows per pilaster bay, eight attic windows, regular side openings)
with no irregular overlapping openings; silhouette detail (lettered panels,
cornice, pilasters) is evidenced, not invented, and regular windows were not
complicated. No stage-5 regression found.

Next fixes: step the side walls themselves, not only their copings; give the
buff elevations a brick read distinct from flat trim; refine 1950s infill
bays. Ship as PASS.
