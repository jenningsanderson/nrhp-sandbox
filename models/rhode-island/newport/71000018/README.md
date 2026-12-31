---
nrhp_ref: '71000018'
name: Baldwin, Charles H., House
state: rhode-island
county: Newport
city: Newport
address: Bellevue Ave., opposite Perry St.
gers_id: 3dc71e24-5de1-4135-9c43-8891a7906bb4
overture_version: 3
status: finished
lon: -71.3078987
lat: 41.4789682
eave_height_m: 8.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000018
sculpt: sculpt.py
anchor:
  lon: -71.3078987
  lat: 41.4789682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000009e29755b3d351c06e0fe7864bbd4440aac25554b3d351c05c2e2cc94bbd4440756a78c4b2d351c09eefa7c64bbd44404bebcac2b2d351c09d03159f4cbd44408143a852b3d351c05c4299a14cbd4440b6e33c52b3d351c03e29eed34cbd4440219793abb3d351c0d3e8c4d44cbd44402db87aa9b3d351c07927fad74dbd4440874b3382b2d351c0fca9f1d24dbd44403f6ebf7cb2d351c04e40b8a750bd4440ce0e023cb3d351c0a13e13ab50bd4440da2fe939b3d351c0b8c260a351bd4440b63cc560b4d351c0354069a851bd44408cbd175fb4d351c0b2fff0a952bd4440c6cf903bb6d351c0827b54b252bd444026efd23cb6d351c00041142752bd44405bbd7960b6d351c09400eb2752bd4440afbbd463b6d351c036d0d78750bd4440130b7c45b7d351c01e8e098c50bd4440fcc8ad49b7d351c002953b7d4ebd4440437bab64b6d351c019d709794ebd444002ba2f67b6d351c08b7e7e294dbd44402060addab5d351c0cd3ffa264dbd4440a9fe9cddb5d351c027497c934bbd444009e29755b3d351c06e0fe7864bbd4440
  bbox:
  - -71.308062
  - 41.4788674
  - -71.307769
  - 41.4790862
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: 284ffd61-7c52-4341-900c-bbb4653e5578
  rejudge_agent: 9d7e1d98-eae7-49a4-a8ef-65bc593f7d6e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000018 — Baldwin, Charles H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge fix), `stage-7.gltf` (re-judge fix; no stage-6, judge gate),
`stage-9.gltf` (re-judge fix; no stage-8, judge gate),
`stage-10.gltf` (final re-judge fix).
Stage-10 = candidate (sha256 1d356436b330ca34), verified standalone
from the folder: rerunning `sculpt.py` reproduces `candidate.gltf`
byte-for-byte, palette included. Rendered facade-facing (az0/90/180/270
plus iso45/225) and compared with the nomination photos.
**Held, awaiting independent re-judge; no stage-10 score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1877-78 Potter & Robinson Queen Anne/shingle: 'large, irregularly rectangular house, about eighty by sixty feet, two-and-one-half storeys high under steep, many-gabled roofs'; 'faced with brick, clapboards and shingles, in that order from the ground floor upwards'; 'towering, pilastered chimneys'; 'long and deep porch, with turned columns on brick pedestals, which stretches across the front... breaks forward into a porte-cochere'; half-timbered/panelled walls, window mullioning. Photo: steep cross-gables, projecting bay, porch across front, tall chimney.

## Match decision

Confident: top candidate 3dc71e24 v3 score 90.0 point-in-footprint, area 410.7m2 (24x24m incl. porch/service wing vs documented 80x60ft=24.4x18.3m main), margin over next (24.7).
Chosen GERS 3dc71e24-5de1-4135-9c43-8891a7906bb4 (Overture version 3, score 90.0, dist 0.0m, area 410.7m2).
Anchor = footprint ring vertex-mean (-71.3078987, 41.4789682), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. 2.5 storeys under steep many-gabled roofs; eave 8m, gable/chimney tops 13.5m from photo proportions; Overture h6.2 rejected as too low.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Stage 5 — judge fix

Independent judge on stage-3: 3/3.5/3/2.5/4 = 3.20, verdict HELD,
footprintProblem: none. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Cross-gable roofs rebuilt at main eave/ridge heights and run back to the main ridge (service/bay roofs likewise run into the main slope) so roof planes intersect in valleys with no open triangular holes; documented brick ground floor / clapboard middle / shingle upper tiers in three distinct tones (brick as a signature material, shingle gable triangles); brick pilastered chimneys with dark caps; turned porch columns with rings on brick pedestals; half-timber studs and diagonal braces.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs, proud glazing, valid wall texture.
Reproducibility: `write_model` is called with `catch_value_error` +
`set_bm_root`, so its out-of-tree path-reporting crash no longer aborts
the run after writing and before the palette is applied; a rerun in the
folder reproduces the candidate exactly (sha256 54f0b256806e5cb5).
Facade renders: six-view facade/iso sheet rendered from the stage-5
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 7 — re-judge fix

Independent re-judge on stage-5: 2.5/3.5/3/3.5/4 = 3.30, verdict HELD,
footprintProblem: none. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Cross-gable valley closed with panelized underlay slopes beneath both cross-gable slopes and the main slope behind them, so intersecting valley planes no longer read as a see-through hole beside the chimney. Steep front cross-gables now read: proud shingled gable triangles (new shingle material, distinct from roof and from clapboard) with pale bargeboards and the gable sash explicitly on the triangle — no floating sash; the north main-gable sash, covered by the bay-wing roof, was removed rather than left floating in the slope, and the south main-gable sash sits on its shingle triangle. Porch roof rebuilt as a sloped panelized plane across the front instead of a flat cap slab.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m), explicit proud opening
panels on inner/recessed faces where the centroid-outward offset would
bury them, valid wall texture. Reproducibility: standalone rerun of
`sculpt.py` in the folder reproduces `candidate.gltf` byte-for-byte
(sha256 2362ac9bddec635511073d2b9241243bf7378a7166c1c8d8c18f7aa04c00e4e4); `rounds/stage-7.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-7
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 9 — re-judge fix

Independent re-judge on stage-7: 3/3.5/3/3.5/4 = 3.40, verdict HELD,
footprintProblem: none. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Cross-gable valleys rebuilt as correctly intersecting, clipped
roof planes: main east slope is cut along the valley lines from each
cross eave corner to the ridge point, cross slopes end on those same
valley lines with dark valley flashing, and the stage-7 underlay patch
planes and interior (back) gable triangles are removed -- no tan wall
patch intruding into the slope and no diagonal slab cutting across it.
Service-wing and north-bay roofs likewise omit their interior end
triangles. South main-gable sash re-placed centred and only centimetres
proud of its shingled triangle, narrower and lower, with sill and centre
mullion; front cross-gable sash remain on their shingled triangles.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m; roof quads now
grid-panelized in both directions), explicit proud opening panels on
inner/recessed faces where the centroid-outward offset would bury
them, valid wall texture and glTF structure. Reproducibility:
standalone rerun of `sculpt.py` in the folder reproduces
`candidate.gltf` byte-for-byte (sha256 69e75da3dc3b2f7ddd7e69fe0f67e72f23f2a9e3e073971c03436ca47966b346);
`rounds/stage-9.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-9
candidate and checked against the nomination Section 7 text and photos
before shipping (sheet sha256 321993dd872be4b021cede0ff485f40b84e7845038ecd579aedf025e22e5e778).
Held, publishable false, awaiting independent re-judge.

## Stage 10 — final re-judge fix

Independent re-judge on stage-9: 3/3.5/3/3.5/4 = 3.40, verdict HELD,
footprintProblem: none. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Root cause found: every gable-end "fan" joined points on the slope edge
to the apex -- collinear slivers, not a filled triangle -- so the main
gable interiors were open (the white see-through hole beside the
chimneys in az0/az180, the south sash floating over background above a
flat-topped tan wall patch, and the valley flashing strip floating
across the hole). Fixes: a real filled, barycentric-grid panelized
(~0.9m) shingled gable-wall plane at each main end (u=-10 and u=11,
edges exactly on the main roof slopes v=-7..1..9, h=8..12.6, so the
wall intersects both roof planes), the same filled triangle for both
front cross-gables (sash proud on that wall, centred under the apex),
and the same fix in the shared `gable()` helper, closing the
service-wing and north-bay gable ends too. The south sash now sits
centred and centimetres proud of its filled shingled triangle; the
valley flashing now lies on the roof/gable edge, not over background.
Systemic: explicit signature colours with `baseColorFactor` on every
material (wall/roof/trim/accent/brick/shingle, no blanks), panelized
walls/roofs/openings/gable triangles, proud opening panels, valid
glTF structure. Reproducibility: standalone rerun of `sculpt.py` in
the folder reproduces `candidate.gltf` byte-for-byte
(sha256 1d356436b330ca34439e958c7bb125867fe17a9027a6f40c559e62fc61e171af);
`rounds/stage-10.gltf` is that candidate.
Facade renders: six-view facade/iso sheet (az0/90/180/270 el6,
iso45/225 el28, per-pixel z-buffer) rendered from the stage-10
candidate and checked against the nomination photos
(sheet sha256 e171442b28c1ea4ae8df8ae7dfe8eff16ce61666fdde79869f587963afe30412).
Pixel background check: 148 sampled interior points of the south
gable triangle in az180 and 148 of the north gable triangle in az0 --
0 background pixels in either view; the former hole points
(v=-3..4, h=9.5..11) now sample shingle (119,99,76), not background.
Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 71000018 Baldwin, Charles H., House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000018-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 3/3.5/3/2.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof planes overlap with open triangular holes at cross-gable peaks; documented brick/clapboard/shingle tiers collapse to uniform tan-brown
footprintProblem: none

## Identity / match

Confident: 3dc71e24 score 90 point-in-footprint, 410.7m2 incl porch/service wing vs documented 80x60ft main.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: 2.5-storey many-gabled mass, projecting bay, porch+porte-cochere present; cross-gable roofs intersect badly with see-through gaps.
- Openings: regular tall sash, gable windows; porch fenestration sparse.
- Features: porch columns/pedestals, tall chimneys (tan, not brick/pilastered), half-timber only as dark belt lines.
- Materials: single brown wall, dark roof; brick ground floor not distinguished. No blank materials.
- Footprint: fits chosen footprint incl porch.

## Fix list (next round)

1. Close cross-gable roof intersections/holes; steepen/align gable peaks.
2. Brick ground floor + clapboard + shingle tiers; brick chimneys.
3. Turned porch columns/half-timber panel detail.

## Independent re-judge — stage-5

Independent critical re-judge (did not sculpt; depth-2). Own z-buffer
facade/iso renders (az 0/90/180/270, iso 45/225) from candidate.gltf in
cache-newport-4/rejudge5/71000018-rejudge5.jpg, scored vs nomination
Section 7 + photos. Candidate sha256 54f0b256806e5cb5 = rounds/stage-5.gltf
verified; in-folder temp-copy rerun of sculpt.py reproduced candidate
byte-for-byte, palette included (brick signature material, no blank
materials). README stage-5 account checked against the model. Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 2.5/3.5/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Cross-gable valley still open — white see-through triangular hole beside the main chimney in az0/az180, with a sash window floating in the roof slope; front reads as one plain roof slope, not the photographed steep cross-gables
footprintProblem: none

- Massing: 2.5-storey many-gabled intent, projecting bay, porch/porte-cochere present, but roof intersections still fail at the chimney valley and front gables are flattened into the main slope.
- Openings: regular tall sash with mullions; upper front windows sit in the roof plane rather than gable walls.
- Features: turned porch columns on brick pedestals, brick pilastered chimneys with dark caps, half-timber studs/diagonals (diagonals over-bold); porch roof does not read across the front in az90.
- Materials: documented brick ground / clapboard middle / shingle upper tiers now three distinct tones, brick chimneys.
- Footprint: fits chosen footprint incl. porch/service wing.
Fix next: close the chimney-valley hole with real intersecting roof planes, restore front cross-gable walls around upper windows, carry porch roof across front.

## Independent re-judge — stage-7

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az 0/90/180/270 el6, iso 45/225 el28) from
candidate.gltf in cache-newport-4/rejudge7/71000018-rejudge7.jpg, scored
vs nomination Section 7 + photos. Candidate sha256
2362ac9bddec635511073d2b9241243bf7378a7166c1c8d8c18f7aa04c00e4e4 =
rounds/stage-7.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/3.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Cross-gable valley is closed but still reads wrong — az180 a black sash sits on a tan wall patch intruding into the roof slope beside the chimney with a diagonal roof plane cutting across, and iso 45/225 show a pale flat valley patch, not intersecting steep roof planes
footprintProblem: none

- Massing: front (az90) steep cross-gables now read with shingled triangles, pale bargeboards and gable sash on the triangle (stage-7 fix verified); side/rear roof planes still overlap as slabs and the valley patch/sash-in-slope persist az180.
- Openings: regular sash both storeys, gable sash correctly placed on front triangles; the az180 slope sash is the exception.
- Features: long front porch with sloped roof across the front and porte-cochere (az90, fix verified), pilastered chimneys, half-timbering hinted; porch columns thin vs photographed turned columns on brick pedestals.
- Materials: documented brick/clapboard/shingle tiers separated ground-up, roof distinct; no blank materials.
- Footprint: rooted in matched footprint, no footprint problem.
Fix next: rebuild az180 valley as true intersecting roof planes in roof material, move/remove the slope sash onto a real gable wall.

## Independent re-judge — stage-9

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az0/90/180/270 el6, iso45/225 el28; az =
camera compass bearing) from candidate.gltf in
cache-newport-4/rejudge9/71000018-rejudge9.jpg, scored vs nomination
Section 7 + photos. Candidate sha256
69e75da3dc3b2f7ddd7e69fe0f67e72f23f2a9e3e073971c03436ca47966b346 =
rounds/stage-9.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/3.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Front cross-gable valleys now intersect cleanly (iso45), but a white see-through triangular hole remains beside the chimneys in az0/az180 — sampled pixels are exact background, with a diagonal flashing strip floating across it and the sash below on a tan slope-topped wall patch
footprintProblem: none

- Massing: 2.5-storey many-gabled mass, projecting bay, porch/porte-cochere; stage-9 clipped valley planes verified on the front cross-gables (iso45, no tan patch/slab), but the az0/az180 valley hole persists.
- Openings: regular tall sash with mullions, front gable sash centred on shingled triangles; the az180 sash under the hole is the exception.
- Features: long front porch with sloped roof, turned columns on brick pedestals, pilastered brick chimneys, half-timber studs/diagonals; porte-cochere cap reads flat and porch columns are thin vs the photo.
- Materials: documented brick ground / clapboard middle / shingle upper tiers separated, roof distinct; no blank materials.
- Footprint: rooted in matched footprint incl. porch/service wing, no footprint problem.
Fix next: close the az0/az180 chimney-valley hole with a real intersecting roof/gable-wall plane in roof or shingle material (not background), and seat its sash on that wall.

## Independent re-judge — stage-10

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az0/90/180/270 el6, iso45/225 el28) from
candidate.gltf in cache-newport-4/rejudge10/71000018-rejudge10.jpg,
scored vs nomination Section 7 + photos (exterior pg-03). Candidate
sha256 1d356436b330ca34439e958c7bb125867fe17a9027a6f40c559e62fc61e171af
= rounds/stage-10.gltf verified; cache-copy rerun of sculpt.py
reproduced candidate byte-for-byte. Pixel background check: flood-fill
from image border on az0 and az180 — 0 enclosed background pixels in
the upper gable region of either view (enclosed background lower down
is legitimate porch openings); the stage-9 see-through triangular hole
beside the chimneys is closed, gable interiors are solid shingle and
the az180 sash sits centred on its filled triangle. Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Rear/west (az270) roof still reads as one plain slab and porch columns are thin with a flat porte-cochere cap vs the photographed turned columns and gabled porte-cochere; half-timber diagonals over-bold
footprintProblem: none

- Massing: 2.5-storey many-gabled mass, projecting bay, porch/porte-cochere; stage-10 filled gable walls verified — front cross-gable valleys intersect cleanly (iso45), main gable ends solid in az0/az180 with no see-through hole.
- Openings: regular tall sash with mullions both storeys, gable sash centred on shingled triangles front and south; no floating sash.
- Features: long front porch with sloped roof, columns on brick pedestals, pilastered brick chimneys, half-timber studs/diagonals; columns thin and porte-cochere cap flat vs photo.
- Materials: documented brick ground / clapboard middle / shingle upper tiers separated, roof distinct; no blank materials.
- Footprint: rooted in matched footprint incl. porch/service wing, no footprint problem.
