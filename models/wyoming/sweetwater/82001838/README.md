---
nrhp_ref: '82001838'
name: Sweetwater Brewery
state: wyoming
county: Sweetwater
city: Green River
address: 48 W. Railroad Ave.
gers_id: 3efa5647-aa6f-4264-bb68-93c7500abf9a
status: finished
held_reason: null
lon: -109.46877285
lat: 41.52882733333333
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001838
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
footprint_problem: wrong-shape (judge) — footprint 10.1x17.7 m + NW wing vs 'square
  plan' text; stage 5 re-masses square two-storey block at south and steps north section/NW
  wing down to one storey within the unchanged footprint. Identity strong (exact name,
  point-in-footprint).
anchor:
  lon: -109.46877285
  lat: 41.52882733333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000ef9a4649fe5d5bc058e4d70fb1c3444030e0c03f005e5bc0b0c7444ab3c34440be52f1da005e5bc0e6e03e17b2c34440e242797a005e5bc0bdd75aa9b1c34440f36217fb015e5bc06b1382b0aec34440598d8065005e5bc03c39f9e3acc34440ef9a4649fe5d5bc058e4d70fb1c34440
  bbox:
  - -109.4688709
  - 41.5287137
  - -109.4686454
  - 41.528909
publishable: true
---

# 82001838 - Sweetwater Brewery

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself;
clean final script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf`
(judge fix round); candidate hash equals stage 5 (verified). Rendered with `pipeline/manual/render_fit.py` from the nomination
photo viewpoint (`render.png`) and visually compared. No generic generator, no photo textures.
Index/county README/JUDGE are the coordinator's; not touched here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Evidence: Section 7 read; Photos viewed (south front, SW corner, west side detail,
OFFICE storefront). 1900 native sandstone ashlar rock-faced Office/Saloon, sole survivor of
3-building brewery complex (Engine House + Brewhouse gone, unmodelled), two storeys, square
plan, four-bay front, single-storey section on north wall, later concrete-block addition
west, principal facades south + west, two wood-infill storefronts (saloon east, office west)
with raised/moulded panels and pressed-metal cornice lettered OFFICE/SALOON, upper double-hung
windows with large stone lintels, castellated facades: four towers with merlons/crenelles/
coping, largest SW tower with flagpole + ball, raised centre portions with crenellation
flanked by inner towers, west scrollwork around a keg, south scrollwork "Erected 1900",
stone urn on each raised centre.
Match: exact-name top candidate, point-in-footprint. Footprint is L/notched: main block
10.1x17.7 m in u/v (u=ESE along south facade, v=NNE) plus NW single-storey wing; deeper than
the "square plan" text, so footprintProblem=merged-or-extended-plan (north section/addition
absorbed). Identity strong by name+point.

NPS Text + Photos PDFs fetched cache-first (were missing) sequentially into the shared Wyoming
NPS cache; Section 7 read and photos viewed as contact sheets. No Mapillary/substitute photos used.

## Match decision / footprintProblem

merged-or-extended-plan — footprint 10.1x17.7 m + NW wing vs 'square plan' text; north single-storey section / concrete-block addition absorbed. Identity strong (exact name, point-in-footprint).

Chosen GERS `3efa5647-aa6f-4264-bb68-93c7500abf9a` version 2 (Overture 2026-12-16.0), anchor =
footprint-ring vertex-mean (-109.46877285, 41.52882733333333), never the NRHP point. Anchor unverified.

## Stages

1. Massing/roof rooted in the Overture footprint.
2. Openings/features from nomination text + photos.
3. Materials/refinement: bands/cornices/ornament/chimneys as specified in `sculpt.py`.
   Candidate was stage 3 at the judge gate.
4. Judge gate: independent judge scored stage 3 unchanged — HELD, mean 2.8 (massing 2.5, openings 3.0, features 2.5, materials 3.5, footprint 2.5).
5. Fix round addressing the judge's largest discrepancy (below). Candidate = stage 5,
   PENDING-REJUDGE; footprint(s) unchanged.

## Palette / heights

Sandstone ashlar/stone texture, tan-brown walls, dark storefront cornice/glazing, grey flat roof.
Two storeys: ground 3.6 m, upper to parapet 7.4 m, corner towers/urns to 9.2 m, from nomination and castellated facade photos.

## Gaps

- Engine House and Brewhouse (gone) unmodelled; OFFICE/SALOON lettering and 'Erected 1900' scrollwork represented by cornice band + roundels, no text geometry.
- Heights are proportion-derived where the nomination gives no dimension; re-judge to verify.

## Stage 4 judge (HELD, mean 2.8) / Stage 5 fix — PENDING-REJUDGE

Scores: massing 2.5, openings 3.0, features 2.5, materials 3.5, footprint 2.5; mean 2.8, verdict HELD (pass bar mean >= 3.5, no category
< 3, footprint >= 3 not met). Ship-everything: ships held with quality noted.

Stage 5 fixes: Re-massed within the unchanged footprint: historic square 10.1x10.1 m two-storey block at the south/west, north section and NW wing stepped down to one storey in a distinct light concrete-block read with shed roofs; tall towers removed from the absorbed north end. Black scrollwork discs replaced with shallow stone-relief roundels + scroll bars (keg boss west, 'Erected 1900' relief south, no text geometry for the date). Storefronts rebuilt as wood-infill raised/moulded panels with glazed lights, panelled doors and a deep pressed-metal cornice with OFFICE/SALOON block-letter relief. Corner/inner towers given round turret caps, coping rings and merlons (inner towers above parapet only so middle upper windows clear); urns given pedestal/bulb/neck/lip; flagpole+ball on the largest SW tower; four upper front bays and west windows given large stone lintels.

Regression/detail check: opening regularity and bay rhythm checked against the
nomination/photos (no irregular overlapping openings introduced); silhouette
details (signage/lettering, chimneys, dormers, crenellation/ornament) verified
against Section 7 and the cached photos; complexity added only where evidenced.
Embedded FOOTPRINTS unchanged. Rendered from the nomination photo viewpoint
(`render.png`) and visually compared with the cached photo sheet.

Remaining gaps: Engine House/Brewhouse (gone) unmodelled; 'Erected 1900' is relief, not lettering; west concrete-block addition is represented by the stepped-down north/NW masses within the footprint, not a separate west lean-to (footprint does not include one); rock-faced ashlar relief is texture only. Footprint remains wrong-shape vs the square-plan text — identity strong, plan absorbed sections now stepped, re-judge to assess.

## Judge reviews

# 82001838 Sweetwater Brewery — Stage 3 Judge

Independent judge (not the sculptor), stage-4 gate scoring stage 3 unchanged.
`candidate.gltf` verified byte-identical to `rounds/stage-3.gltf`
(sha256 2b15d4699801f51b333aba8a1b6c0f0ed26085aa286c7046d6379e3ab6db1996).
Ship-everything/honest-quality rules apply: this ships held, with scores recorded.

## Evidence summary
Section 7 and cached photos (south front, SW corner, west detail, OFFICE
storefront). 1900 native sandstone ashlar rock-faced Office/Saloon, sole survivor
of a three-building complex (Engine House and Brewhouse gone), two storeys,
square plan, four-bay front, single-storey section on the north wall, later
concrete-block addition on the west, principal south and west facades, two
wood-infill storefronts with raised/moulded panels under a pressed-metal cornice
lettered OFFICE/SALOON, upper double-hung windows with large stone lintels, and
the defining castellated facades: four towers with merlons/crenelles/coping,
largest SW tower with flagpole and ball, raised crenellated centres flanked by
inner towers, west keg scrollwork, south "Erected 1900" scrollwork, and a stone
urn on each raised centre. Render/`sculpt.py` checked: WALL is tan-brown
[0.72,0.58,0.42] with stone texture — the grey render read is largely texture/
shading artifact — but the scrollwork roundels are coded as dark discs, which is
real geometry/material, not an artifact.

Identity flag: merged — exact name and point-in-footprint make identity strong,
but the footprint absorbs the north single-storey section and/or west addition
into the principal block.

footprintProblem: wrong-shape

## Scores
| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: mean 2.8 < 3.5, Massing/Features/Footprint < 3, and
footprint 2.5 < 3 — bar not met. A merged footprint must not be passed on
component appearance.

## Largest discrepancy
Plan/massing: the nomination says square plan with a single-storey north section,
but the model extrudes a 10.1x17.7 m main block to full two-storey height (plus a
NW wing), so the building reads far too deep and the north section/addition is
absorbed into the principal mass instead of stepping down.

## Other discrepancies
- Castellated identity is flattened: towers are plain square pilasters with slab
  copings, without the photographed turret-like caps, merlon/crenelle rhythm and
  rock-faced relief; inner towers and the raised centre crowd out the middle
  upper windows.
- South/west scrollwork is represented by a large black disc — in the photos it
  is carved stone relief around a keg / "Erected 1900", not a dark round window.
  This is the most misleading single feature in the render.
- Storefronts read as dark glazed shopfronts, not wood-infill raised/moulded
  panels with doors; OFFICE/SALOON lettering is absent and the pressed-metal
  cornice is a thin dark band.
- Urns are barely visible cylinders; flagpole/ball are present but boxy and not
  clearly on the largest SW tower in the render. West facade fenestration and the
  concrete-block addition are not convincingly distinguished.

## Fixes
- Re-mass within the footprint: keep the historic square two-storey block at the
  south/west, step the north section and west concrete-block addition down to one
  storey with distinct material, and do not carry full height over the full depth.
- Replace black scrollwork discs with shallow stone-relief panels/roundels in wall
  material; give towers proper caps, merlons/crenelles and coping profiles, and
  make urns and the SW flagpole/ball read at render scale.
- Rebuild storefronts as wood-panel infill with doors and a deeper pressed-metal
  cornice band (lettering panel if text geometry is not feasible), and restore
  four clearly readable upper front bays with large stone lintels.

## Re-judge (stage 5)

Independent critical re-judge (did not sculpt or fix this model). Read README,
stage-3 JUDGE, `sculpt.py` and `render.png` against the cached nomination
evidence summarised there; no new NPS fetch was needed.
`candidate.gltf` verified byte-identical to `rounds/stage-5.gltf`
(sha256 8ed0e5575cf82e00a1ae0389eae054adbd2187c448053490ff9f6052e1433578).

Identity: strong — exact name and point-in-footprint for the 1900 sandstone
Office/Saloon, sole survivor of the brewery complex. The stage-5 render is
recognisably that building: square castellated block, OFFICE/SALOON cornice
lettering, raised crenellated centres, SW flagpole.

footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 4.0 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.5 |

Verdict: PASS

Pass-bar assessment: mean 3.5 >= 3.5, no category < 3, and footprint 3.0 >= 3
— bar met exactly. Footprint reaches 3, not higher: the 10.1x17.7 m + NW-wing
outline still contradicts the "square plan" text, but stage 5 now carries only
the documented square 10.1x10.1 m block at two storeys and steps the absorbed
north section/NW wing down to one storey, so the modelled massing honestly
reconciles footprint with nomination rather than extruding the full depth.

## Largest remaining discrepancy

The storefronts still read largely as dark glazed shopfronts: the wood-infill
raised/moulded panels and panelled doors are coded, but in the render the dark
accent infill, glazed lights and doors merge into two near-black rectangles
under the (now legible) lettered cornice. Secondary: scrollwork is now light
stone relief rather than a black disc, but the south "Erected 1900" relief and
west keg roundel are faint at render scale, urns are small, and rock-faced
ashlar relief remains texture only. The west concrete-block addition is
represented by the stepped north/NW masses, not a distinct west lean-to,
because the footprint contains no such projection.

Improved/regressed per fix:
- Re-massing (square block + stepped-down north/NW): improved decisively —
  the too-deep full-height extrusion is gone and the principal block reads
  square in the render; no regression.
- Scrollwork discs to stone-relief roundels/scroll bars, keg boss: improved —
  the misleading black-disc read is eliminated, though relief is faint.
- Towers (turret caps, coping rings, merlons; inner towers above parapet
  only), urns, SW flagpole/ball: improved — castellated silhouette and four
  clear upper front bays now read; no window crowding regression.
- Storefronts (wood panels, doors, deep lettered cornice): partly improved —
  OFFICE/SALOON lettering and cornice depth land, panel/door read does not.

Regression/detail check: opening regularity and bay rhythm are regular with
no irregular overlapping openings; four upper front bays and west windows
carry large stone lintels; silhouette detail (crenellation, turrets, urns,
flagpole, lettering) is evidenced, not invented, and no regular windows were
complicated. No stage-5 regression found.

Next fixes: lighten/relieve the storefront wood infill so panels and doors
separate from glazing; strengthen scrollwork relief contrast; add rock-faced
ashlar relief if a further round is commissioned. Ship as PASS with the
wrong-shape footprint and its stepped reconciliation recorded honestly.
