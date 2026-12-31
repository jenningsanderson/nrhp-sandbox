---
nrhp_ref: '71000023'
name: Griswold, John, House
state: rhode-island
county: Newport
city: Newport
address: 76 Bellevue Ave
gers_id: f475b8f5-399a-4285-87fb-c0d1c23885b1
overture_version: 3
status: finished
lon: -71.3081054
lat: 41.4857349
eave_height_m: 8.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000023
sculpt: sculpt.py
anchor:
  lon: -71.3081054
  lat: 41.4857349
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a00000067f2cd36b7d351c0e2bc491d2ebe444055ccf742b7d351c065259ccc2ebe4440cbe2b496b8d351c059bf99982ebe4440e33b8ca4b8d351c0fa9cbb5d2fbe4440b94379d5b9d351c06bb4c12e2fbe4440a1eaa1c7b9d351c0cad69f692ebe444065b5aff2bad351c03ceea53a2ebe4440cad9e0e9bad351c072edfabb2dbe4440acee4740bbd351c024f48eae2dbe4440d0c42a94bbd351c03046240a2dbe44405347228fbbd351c0aeddd15a2cbe44406ace0bc1bbd351c0722145532cbe4440470f327fbbd351c0ebbf739428be4440d12f5bfcb7d351c0d93add1e29be4440c0098508b8d351c0c7e358cd29be444007019e59b7d351c062d630e829be44400d068d4fb7d351c00f208d5429be4440fc2a0a05b6d351c086c6b88729be4440f6251b0fb6d351c0d97c5c1b2abe444026378aacb5d351c050f5752a2abe4440a3cb9bc3b5d351c0498e2a792bbe44406461e355b1d351c0ccf67c282cbe4440cffd309db1d351c0a6b2cd3230be44400e68e90ab6d351c08e8aa4822fbe444085b2f0f5b5d351c030e4c74e2ebe444067f2cd36b7d351c0e2bc491d2ebe4440
  bbox:
  - -71.3083346
  - 41.4856134
  - -71.3076987
  - 41.4858459
publishable: true
held_reason: null
footprint_problem: too-big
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
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: 79096025-ff0f-4aa1-8c81-baecdb4a8dc0
  rejudge_agent: ff97c711-2924-4c26-85c8-e4b44e9a42f0
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000023 — Griswold, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge fix), `stage-7.gltf` (re-judge fix; no stage-6, judge gate),
`stage-9.gltf` (re-judge fix; no stage-8, judge gate).
Stage-9 = candidate (sha256 80f8096f5be50310), verified standalone
from the folder: rerunning `sculpt.py` reproduces `candidate.gltf`
byte-for-byte, palette included. Rendered facade-facing (S/E/N/W
plus iso SE/NW) and compared with the nomination photos.
**Held, awaiting independent re-judge; no stage-9 score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1861-64 Richard Morris Hunt Stick Style: 'large (about 100 feet by 60 feet), irregularly-shaped house, two-and-a-half stories high, with steep-pitched roofs... clapboarding within a pattern of applied half-timbering, painted light gray'; 'projecting bays and balconies carried on diagonal braces'; 'main entrance through a porte-cochere on the north'; 'porch across west side and part of south... square posts with chamfered corners and prominent knee braces'; 'picturesque main roofs, with gables and hips, covered with patterned slates... open eaves with bracketting, bracing, turned drops'; hexagonal sun-room south; east wing + former stable moved/attached NE as exhibition gallery 1920. Later NHL text: central mansard, polychrome diamond slate, three red brick chimneys, wraparound veranda W/S. Photo: half-timbered projecting bay/balcony on braces, steep gables.

## Match decision

Confident complex: top candidate f475b8f5 v3 score 65.7, dist 4.3m, polygon-overlap 1.00, area 832.2m2; frame u-19..34 x v-11..10 = main house (west, ~30x21m vs documented 100x60ft) + east service/gallery wing. South candidate 381cebb1 is separate Cushing gallery block, rejected. Footprint too-big/complex flagged.
Chosen GERS f475b8f5-399a-4285-87fb-c0d1c23885b1 (Overture version 3, score 65.7, dist 4.3m, area 832.2m2).
Anchor = footprint ring vertex-mean (-71.3081054, 41.4857349), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. 2.5 storeys, steep pitched/mansarded roofs; eave 8.5m, ridge/chimneys 14.5m; Overture h7.3 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Stage 5 — judge fix

Independent judge on stage-3: 3.5/3/2.5/3/3.5 = 3.10, verdict HELD,
footprintProblem: too-big (main house + east gallery wing in the merged footprint). Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Signature projecting bay and balcony rebuilt on large diagonal braces with X-braced balustrade and half-timber studs; hexagonal sun-room glazed on every exposed face with corner posts and a hexagonal pyramid roof, replacing the blank drum; gallery wing fenestrated in two rows with half-timbering; patterned-slate accent courses on the mansard; porte-cochere and porch knee braces; brick chimneys as a signature material.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs, proud glazing, valid wall texture.
Reproducibility: `write_model` is called with `catch_value_error` +
`set_bm_root`, so its out-of-tree path-reporting crash no longer aborts
the run after writing and before the palette is applied; a rerun in the
folder reproduces the candidate exactly (sha256 4a48cade9564c2a5).
Facade renders: six-view facade/iso sheet rendered from the stage-5
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 7 — re-judge fix

Independent re-judge on stage-5: 3.5/3/3/3/3.5 = 3.20, verdict HELD,
footprintProblem: too-big. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Signature bay rebuilt at scale as a deep projecting volume (7m wide, projecting ~4.6m with a further deep balcony) carried on large diagonal braces with bracket drops and side braces, chunky X-braced balustrade, wide paired bay glazing and half-timber studs/diagonals — replacing the miniature flat balcony applique. Gallery wing windows widened to explicit proud wide panels in two rows (the winU width cap had made them slits), half-timbering moved between windows. Blank east gallery end fenestrated in two rows plus a gable window. Glazing colour separated from dark timber.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m), explicit proud opening
panels on inner/recessed faces where the centroid-outward offset would
bury them, valid wall texture. Reproducibility: standalone rerun of
`sculpt.py` in the folder reproduces `candidate.gltf` byte-for-byte
(sha256 6882e584c38252d7cf70b7edd256c3c1c2c8ea68fbad86776c19af189e6a209b); `rounds/stage-7.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-7
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 9 — re-judge fix

Independent re-judge on stage-7: 3.5/3.5/3/3.5/3.5 = 3.40, verdict HELD,
footprintProblem: too-big. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Signature bay enclosed as a projecting volume face-on: solid
framed front/side walls with corner posts, top/bottom beams and a centre
pier around narrower paired glazing (wall piers remain visible), its own
steep gable roof with proud front triangle, bargeboards, ridge cap and
gable window, and no interior back triangle. Large diagonal braces now
read face-on (pair to a centre support post) and from the side (pair
with bracket drops). Balcony made distinct from the bay: moved to the
bay's west side with its own slab, X-braced balustrade and diagonal
supports, instead of a railed slab across the bay front.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m; roof quads now
grid-panelized in both directions), explicit proud opening panels on
inner/recessed faces where the centroid-outward offset would bury
them, valid wall texture and glTF structure. Reproducibility:
standalone rerun of `sculpt.py` in the folder reproduces
`candidate.gltf` byte-for-byte (sha256 80f8096f5be50310b8f65a67b817f515ef4a4e0ce20fb20c0741f8afec86b25a);
`rounds/stage-9.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-9
candidate and checked against the nomination Section 7 text and photos
before shipping (sheet sha256 0c3e8c9312dbd9a042105c9e703829f734729ef4eb7718e8c7a15f0340c79d5d).
Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 71000023 Griswold, John, House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000023-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 3.5/3/2.5/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Signature projecting bay/balcony on diagonal braces (photo) is absent; hexagonal sun-room is a blank round drum and east gallery wing is a plain long block
footprintProblem: too-big

## Identity / match

Confident complex: f475b8f5 score 65.7, 832.2m2 = main house (~100x60ft documented) + east gallery wing, too-big/complex flagged; south Cushing block correctly rejected.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: steep gables/hips, cross-gables, wraparound porch, gallery wing; central mansard not clearly read.
- Openings: regular tall windows, half-timber lines; gallery wing sparse, sun-room blank.
- Features: porch posts, red brick chimneys, stick lines present; knee braces/bracketed open eaves/turned drops absent.
- Materials: light grey clapboard + dark slate plausible; patterned/polychrome slate absent, windows red-brown. No blank materials.
- Footprint: main+wing within merged footprint.

## Fix list (next round)

1. Projecting bay + balcony on diagonal braces; hexagonal glazed sun-room.
2. Patterned slate suggestion, bracketed eaves, porte-cochere north.
3. Fenestrate/detail gallery wing.

## Independent re-judge — stage-5

Independent critical re-judge (did not sculpt; depth-2). Own z-buffer
facade/iso renders (az 0/90/180/270, iso 45/225) from candidate.gltf in
cache-newport-4/rejudge5/71000023-rejudge5.jpg, scored vs nomination
Section 7 + photos. Candidate sha256 4a48cade9564c2a5 = rounds/stage-5.gltf
verified; in-folder temp-copy rerun of sculpt.py reproduced candidate
byte-for-byte, palette included (brick chimneys, no blank materials).
README stage-5 account checked against the model. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3.

Re-judge scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Signature projecting bay/balcony on diagonal braces is only a miniature flat balcony applique on the az180 wall with hairline braces, vs the photographed deep half-timbered bay carried on large braces
footprintProblem: too-big

- Massing: steep gables/hips, central mansard read, wraparound porch, porte-cochere and east gallery wing present; az90 end is a large blank wall.
- Openings: hexagonal sun-room now glazed on exposed faces with corner posts and hex pyramid roof (iso45); gallery wing fenestrated but as narrow slits in two rows.
- Features: X-braced balcony, half-timber studs, porch knee braces present but undersized; patterned/polychrome slate only faint accent courses.
- Materials: light-grey clapboard + dark slate plausible; windows very dark brown.
- Footprint: too-big honestly flagged; main house + east gallery wing in merged footprint.
Fix next: rebuild bay as a truly projecting volume on large diagonal braces, widen gallery windows, break up blank az90 end.

## Independent re-judge — stage-7

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az 0/90/180/270 el6, iso 45/225 el28) from
candidate.gltf in cache-newport-4/rejudge7/71000023-rejudge7.jpg, scored
vs nomination Section 7 + photos. Candidate sha256
6882e584c38252d7cf70b7edd256c3c1c2c8ea68fbad86776c19af189e6a209b =
rounds/stage-7.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Signature bay still does not read as the photographed enclosed projecting bay volume — az0 it is wide glazing behind an X-braced balcony with small bracket drops and a diagonal roof slab crossing above, not a gable-roofed bay carried on large diagonal braces
footprintProblem: too-big

- Massing: irregular main block, steep slate roofs, gallery wing and polygonal sun-room read; bay projection reads in iso/az270 side but not as an enclosed volume face-on.
- Openings: stage-7 fix verified — gallery wing windows now wide panels in two rows (az0/180, was slits) and the east gallery end is fenestrated in two rows plus gable window (az90).
- Features: deep balcony with chunky X-braced balustrade and bracket drops present (az0), half-timbering and porch/porte-cochere present; large diagonal braces and bay gable roof absent as a read.
- Materials: light-grey clapboard, dark half-timber, slate roof and separated dark glazing; no blank materials.
- Footprint: oversize footprint as flagged (too-big), model rooted in it.
Fix next: enclose the bay as a projecting volume with its own steep gable roof, half-timber studs and large diagonal braces back to the wall.

## Independent re-judge — stage-9

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az0/90/180/270 el6, iso45/225 el28; az =
camera compass bearing) from candidate.gltf in
cache-newport-4/rejudge9/71000023-rejudge9.jpg, scored vs nomination
Section 7 + photos. Candidate sha256
80f8096f5be50310b8f65a67b817f515ef4a4e0ce20fb20c0741f8afec86b25a =
rounds/stage-9.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: North wall (az0) still has a large blank pale expanse with a small flat porte-cochere canopy, and the az90 gallery end/roof carries small black brace-end artifacts — the signature bay itself now reads correctly
footprintProblem: too-big

- Massing: irregular main block, steep slate roofs/gables, east gallery wing and polygonal sun-room read; stage-9 bay verified as an enclosed projecting volume face-on (az0) with framed front/side walls, corner posts, centre pier and its own steep gable roof with front triangle and gable window.
- Openings: narrower paired bay glazing with wall piers visible, gallery wing wide panels in two rows, fenestrated east gallery end, glazed hexagonal sun-room (az180).
- Features: large diagonal braces read face-on as a pair to a centre support post and from the side (az270), distinct west-side balcony with X-braced balustrade and diagonal supports, half-timbering, wraparound porch and porte-cochere present.
- Materials: light-grey clapboard, dark half-timber, slate roof, brick chimneys and separated dark glazing; no blank materials, patterned slate only hinted.
- Footprint: oversize footprint as flagged (too-big, main house + east gallery wing), model rooted in it.
