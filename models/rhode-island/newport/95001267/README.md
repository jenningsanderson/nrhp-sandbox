---
nrhp_ref: '95001267'
name: Clambake Club of Newport
state: rhode-island
county: Newport
city: Middletown
address: 353 Tuckerman Ave.
gers_id: 04f5e7db-7492-430d-ab02-722092092c0d
overture_version: 2
status: finished
lon: -71.2751097
lat: 41.4799342
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001267
sculpt: sculpt.py
anchor:
  lon: -71.2751097
  lat: 41.4799342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000eed176a796d151c0b6d617096dbd4440832ff1ec97d151c0c0bae0c270bd4440f9765c9e98d151c0917efb3a70bd444047e3f50599d151c00767a66a71bd4440a042644799d151c02580513871bd44401cd13deb9ad151c0769a160676bd4440163f7c4f9bd151c0f9c0e9b875bd44407575c7629bd151c082a4f4f175bd444057ccadb59cd151c047a6e8ed74bd44409ec3c6069cd151c00d665ded72bd4440a424da449cd151c0e9bd8cbd72bd444010de68119bd151c014bf73396fbd444080d591239dd151c01bca9aa26dbd4440c7e0174d9dd151c0d48d661b6ebd4440bbb9f8db9ed151c033260eea6cbd444002243f879ed151c01ca2c0f16bbd444019ea0b7ca0d151c0d5e18d716abd4440aec387c89fd151c04ea8966368bd4440a92391c79dd151c0f9a303ed69bd44408c97b89f9dd151c094de927769bd44404578c59d9cd151c0ca7b8b3d6abd4440ceba90589cd151c083a1b37169bd444076ee2c309ad151c01d8e53196bbd4440f2de628f9ad151c04c8281316cbd44400bdfb18e99d151c057a0ccf56cbd4440466d2c7299d151c034cae9a16cbd444000db0b1698d151c015c5abac6dbd44401277ab9d97d151c0e674594c6cbd4440eed176a796d151c0b6d617096dbd4440
  bbox:
  - -71.2754202
  - 41.4797482
  - -71.2748202
  - 41.4801643
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 5658eb37-e3d3-4b6e-8780-5568dc087885
  rejudge_agent: 9a75c63b-a502-4231-8404-d1ffc41a1706
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001267 — Clambake Club of Newport

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `79bbfc20f0ed22455c4b8869a2b8eb9fdcc12e7076ffd870efc42996dc9618ca`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'one-story, wood-framed building with an L-shape plan... gabled roofs enclose each leg... horizontal weathered cedar-board siding... main roofs cedar shingles punctuated by large stone chimneys... stone foundation/piers'; north elevation 'cross-gabled projecting bay forms main entrance, arched fan-light above door, sidelights, flat roof on two stone piers; east secondary cross-gabled bay with large six-part multi-light window'; south 'series of enclosed porches with large single-light windows, cross-gabled Members Room bay with projecting bay window'. Photo 1 north: long low shingled gabled range, stone chimneys, entrance canopy centre.

## Match decision

Chosen named 'Clambake Club of Newport' 04f5e7db v2 score 61.3 name-sim 1.00, dist 3.7m, area 793.6m2, L-plan 50.4x46.0m bbox. Site also has Chef's/Guest cottages: main clubhouse only, one-of-several.
Chosen GERS 04f5e7db-7492-430d-ab02-722092092c0d (Overture version 2).
Anchor = footprint ring vertex-mean (-71.27510965, 41.47993420), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; One storey eave 3.6m, main gable ridges 7.4m, stone chimneys above.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.1, HELD)

Openings enlarged/regularized: south enclosed-porch large single-light windows, north multi-light windows with muntin bars, six-part Long Room window, Members Room cross-gabled bay with projecting bay window, legible entrance fanlight/sidelights and flat canopy on stone piers. Cedar-board wall, darker cedar-shingle roof and stone foundation/chimneys separated in tone; 0.9 m panelization suppresses diagonals. One-of-several, main clubhouse only.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `df532d9e277e4307d8a6a5fce545ec40fde90dccf697ef75d90d891f3c0a2db6`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.2, HELD)

Entrance fanlight/sidelights and east six-part Long Room window made legible at facade scale: pale trim surrounds proud of the cedar boards, enlarged fanlight glazing with radial bars, sidelight glazing with bars, six Long Room lights each subdivided with head trim and sill on a cross-gabled bay now protruding east (previously inside the north-south leg and invisible), sidelights moved clear of the stone piers, canopy lowered so the fanlight reads above it, north window trim heads. Cedar contrast separated: weathered cedar-board walls lightened, cedar-shingle roof darkened, pale trim, stone foundation/chimneys. Main clubhouse only, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `9242b5edb0763b981cb988cde2e1d54cbf06cd9ff23ed42ed228e11a37fe149e`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Stage-9 fix (after independent stage-7 re-judge mean 3.3, HELD)

Entrance fanlight/sidelights enlarged to documented scale as explicit proud boxes on the north face (segment panels flip outward toward the footprint centroid here and buried/covered the glazing, so stage-7 entrance panels were removed): 3.2 m subdivided fanlight with pale trim surround and stepped arched head above a canopy lowered to 2.42-2.64 m on its stone piers, enlarged subdivided sidelights clear of the piers, panelled door with trim surround. South enclosed-porch, Members Room bay, south-wall, west glass-porch and east sliding-door glazing enlarged as large subdivided lights with pale trim surrounds/sills proud of the cedar boards; north windows given pale surrounds, NS-leg west windows proud glazing boxes. Cedar contrast and east Long Room bay kept. Main clubhouse only, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, panelized walls/roofs/gables, openings proud of walls (explicit proud boxes where segment outward flips would bury glazing), subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-9.gltf` (sha256 `92effc20ca5b553c71800155e5ddd4f56751cacf906846320b1e8c18cbc49e4a`), verified standalone from this folder (`rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`, exit 0) and by hash equality (`cmp candidate.gltf rounds/stage-9.gltf`). Facade-facing `render.png` rendered (z-buffer) and checked, with opposite/side elevations checked in scratch. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-9.**

## Stage-10 fix (after independent stage-9 re-judge mean 3.4, HELD; final round)

Entrance rebuilt to documented form (Photo 1): semicircular arched fanlight
(extruded arch prism, r 1.38 m glazing in pale arched trim surround, radial
fan bars, springing bar) set in the cross-gable wholly above and clear of
the flat canopy (canopy 2.32-2.50 m, fanlight springing 2.62 m) instead of
the rectangular fanlight bisected by the canopy; symmetric subdivided
sidelights both clear of the stone piers (piers moved out to u -3.75/1.75
with caps, canopy widened); solid panelled wood double door (warm
door-wood, pale panel mouldings, centre stile, handles) instead of dark
glass. Gable-end/roof relief: cedar-shingle course lines on both slopes of
the EW and NS legs and the entrance/Long Room/Members Room cross-gables,
horizontal board lines and pale bargeboard trim on the west, NS-north,
entrance (above fanlight), Long Room east and Members Room south gable
ends. Enlarged subdivided porch glazing, cedar wall/roof/trim contrast and
east Long Room bay kept. Main clubhouse only, one-of-several.
Explicit documented `baseColorFactor` on every material (8/8, incl. new
door-wood/cedar-light), panelized walls/roofs/gables, openings proud of
walls (explicit proud boxes/prisms where segment outward flips would bury
glazing), subdivided glazing as coherent grids, valid clapboard texture
kind, stone chimneys/foundation. Candidate = `rounds/stage-10.gltf`
(sha256 `3aa275007d0de6116e4cddd187c05a09fa2933202b3eda8a5cd05e2e6c7f1f59`),
verified standalone from this folder (`rm candidate.gltf && ~/.local/bin/uv
run python sculpt.py`, exit 0) and by hash equality (`cmp candidate.gltf
rounds/stage-10.gltf`). Facade-facing `render.png` rendered (z-buffer) and
checked, with opposite/side elevations and an entrance crop checked in
scratch. **Sculptor only — held, publishable false, awaiting independent
re-judge; no score or verdict claimed for stage-10.**

## Judge reviews

# Judge review — 95001267 Clambake Club of Newport

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/95001267.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Named footprint, dist 3.7m, L-plan 50.4x46.0m bbox; main clubhouse only, Chef's/Guest cottages excluded, hence one-of-several.

footprintProblem: one-of-several

Assessment: Low one-storey L-shaped gabled range and large stone chimneys match Photo 1 massing. Weathered cedar palette plausible but wall/roof/trim nearly monochrome brown; heavy panelization triangulation across walls; glazing proud but X-diagonals visible in panes.

Largest discrepancy: Openings too sparse/small and south enclosed porches with large single-light windows barely read; north entrance cross-gable/fanlight/sidelights and east six-part window are not legible at facade scale.

Final scores: massing/roof 3.5, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.1)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Enlarge/regularize porch and multi-light windows per north/south elevation descriptions; legible entrance canopy on stone piers.
- Separate cedar-board wall, cedar-shingle roof and stone tones; suppress panelization diagonals.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `df532d9e277e`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/95001267.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: South enclosed-porch large single-light windows and north multi-light windows enlarged/regularized, Members Room cross-gabled bay and canopy on stone piers present, stone foundation/chimneys separated. Main clubhouse only.

Largest discrepancy: Entrance fanlight/sidelights and east six-part Long Room window are still not legible at facade scale; cedar wall/roof read near-monochrome brown.

footprintProblem: one-of-several

Re-judge scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.2)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `9242b5edb076`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/95001267.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid clapboard texture kind, stone chimneys/foundation,
panelized long walls/roofs, proud glazing — all verified.

Assessment: Cedar contrast is now separated (light board walls, dark shingle
roof, pale trim) and the east cross-gabled bay protrudes with its six-part
Long Room window visible. At facade scale the entrance fanlight/sidelights
still barely read against Photo 1's prominent cross-gabled entrance, openings
remain sparse and small along long blank cedar walls, and the south enclosed
porches' large single-light windows are undersized. Main clubhouse only.

Largest discrepancy: Entrance and porch glazing still undersized/sparse at facade scale versus the documented prominent fanlit entrance and large porch lights.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.0/3.0/3.5/3.5 = 3.3

Verdict: HELD

Further iteration (stage-9): worthwhile — model-bound and improving; enlarging entrance/porch glazing to documented scale could plausibly reach the pass bar.

## Independent re-judge — stage-9

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-9.gltf` (sha256 prefix `92effc20ca5b`); sculpt.py rerun standalone
no-args with `~/.local/bin/uv` in cache scratch (nested repo layout, stage-5 texture
source copied) reproduced candidate.gltf byte-identically. Own facade renders
(4 elevations + 2 iso, per-pixel z-buffer, plus entrance crop) in
cache-newport-9/rejudge-stage9/95001267-z.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on every
material (6/6), valid clapboard texture kind, 0.9 m panelization, proud dark glazing,
stone chimneys/foundation — all verified.

Assessment: Stage-9 fixes partly verified: south enclosed-porch glazing is now large,
subdivided and legible at facade scale, Members Room bay and east six-part Long Room
window read, cedar wall/roof/trim contrast is separated, and the entrance is rebuilt
as proud boxes with a 3.2 m fanlight and enlarged sidelights under a lowered canopy on
stone piers. But at facade scale the entrance still reads as a small rectangular grid
tucked under the cross-gable: the fanlight glazing is rectangular (only the trim head
steps), the canopy bar cuts across the fanlight/sidelight junction, the left sidelight
is hidden behind its pier so the composition is asymmetric, and the door reads as dark
glass rather than wood-panelled. Gable ends and the utilitarian leg remain largely
blank cedar under a blank dark roof. Main clubhouse only, cottages excluded.

Largest discrepancy: Entrance composition still not at documented prominence/form — rectangular fanlight bisected by the canopy, one sidelight pier-hidden, glass-like door — against Photo 1's arched fanlit entrance under its flat canopy.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.0/3.5/3.5 = 3.4

Verdict: HELD

Further iteration (stage-10): worthwhile — model-bound and improving; a truly arched fanlight clear of the canopy, symmetric sidelights, panelled door and gable-end/roof relief could plausibly lift features to the pass bar.

## Independent re-judge — stage-10

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-10.gltf` (sha256 `3aa275007d0de6116e4cddd187c05a09fa2933202b3eda8a5cd05e2e6c7f1f59`);
sculpt.py rerun standalone no-args with `~/.local/bin/uv` in cache scratch (nested repo
layout, copied pipeline, stage-5 texture source) reproduced candidate.gltf
byte-identically. Own facade renders (4 elevations + 2 iso, per-pixel z-buffer, plus
entrance crop) in cache-newport-9/rejudge-stage10/95001267-z.png, compared against
nomination Section 7 text and Photo 1. Category order: massing/roof, openings/bays,
features, materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material (8/8), valid clapboard texture kind, 0.9 m panelization, proud coherent
dark glazing, stone chimneys/foundation/piers — all verified.

Assessment: Stage-10 claims verified in own renders: the fanlight is now a true
semicircular arch with radial fan bars in a pale arched surround, wholly above and
clear of the flat canopy; both subdivided sidelights read symmetrically clear of the
stone piers; the door is a solid panelled wood double door, no longer dark glass;
cedar-shingle course lines run on both main roof slopes and cross-gables, with board
lines and pale bargeboards on the gable ends. South enclosed-porch glazing, Members
Room bay and east six-part Long Room window remain large and legible, and cedar
wall/roof/trim/stone tones are separated. Remaining faults are secondary: some gable
ends and the utilitarian leg stay largely blank flat cedar, roof course striping is
very regular, and the canopy edge overlaps the window beside the entrance. Main
clubhouse only, cottages excluded. Final round — shipped with this honest score.

Largest discrepancy: Blank flat-cedar gable ends/utilitarian leg and overly regular roof course striping against Photo 1's shingled, chimney-punctuated mass — the documented arched fanlit entrance itself now reads at full prominence.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5

Verdict: PASS
