---
nrhp_ref: '71000019'
name: Breakers, The
state: rhode-island
county: Newport
city: Newport
address: Ochre Point Ave.
gers_id: 39b46c7a-370b-4d67-a635-779d1f324052
overture_version: 3
status: finished
lon: -71.2981868
lat: 41.4697453
eave_height_m: 15.5
total_height_m: 24.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000019
sculpt: sculpt.py
anchor:
  lon: -71.2981868
  lat: 41.4697453
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000001b97169a10d351c0707ced9925bc444002a8983913d351c0c19ceada28bc44402b97d75b14d351c0b60e0ef626bc444024d1cb2816d351c0bb21325129bc4440b8454f8017d351c0ec9799e326bc44407de5e6c017d351c0bc6f213427bc44408ec3054518d351c00a270e4526bc44404c5b125619d351c0059e205624bc44409f6dda311ad351c0dc24abc722bc4440a52daef119d351c0a10cfa7722bc44408109dcba1bd351c06129dc3c1fbc4440931ee10f1ad351c086f1892b1dbc4440e778605b1ad351c0c2f5cda21cbc4440dcbf0d8c17d351c029b3412619bc444089658e4017d351c058ef26ae19bc444054e23ac615d351c059993ad917bc44405a8b057415d351c0410fb56d18bc44405a46ea3d15d351c0be30992a18bc444097c3938213d351c08da08c4c1bbc44409708afb813d351c0107fa88f1bbc44405003610212d351c00e7338a91ebc444032607fc811d351c00e1714611ebc444016dade1310d351c0b90c497721bc4440fedc2b4e10d351c0b9686dbf21bc4440349765990fd351c0e285be0523bc4440397f130a11d351c0be61ecce24bc44401b97169a10d351c0707ced9925bc4440
  bbox:
  - -71.2985675
  - 41.4694778
  - -71.2978271
  - 41.4700109
publishable: true
held_reason: null
footprint_problem: too-big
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
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: 79096025-ff0f-4aa1-8c81-baecdb4a8dc0
  rejudge_agent: ff97c711-2924-4c26-85c8-e4b44e9a42f0
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000019 — Breakers, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge fix), `stage-7.gltf` (re-judge fix; no stage-6, judge gate),
`stage-9.gltf` (re-judge fix; no stage-8, judge gate).
Stage-9 = candidate (sha256 45dce95520445e45), verified standalone
from the folder: rerunning `sculpt.py` reproduces `candidate.gltf`
byte-for-byte, palette included. Rendered facade-facing (S/E/N/W
plus iso SE/NW) and compared with the nomination photos.
**Held, awaiting independent re-judge; no stage-9 score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1893-95 Richard Morris Hunt: 'large rectangular structure (about 250 by 150 feet), steel-framed and faced with limestone, of three apparent storeys (and a fourth masked below the cornice) beneath a high decked hipped roof of tile'; 'columns, pilasters, rustication, arcades, an elaborate bracketted cornice, heavily-capped chimneys'; 'one-storey porte-cochere on the west front; slight projection of the south front has a two-storey semi-circular bay; two arms extend east... arcaded loggias at first- and second-floor levels and a balustraded, unroofed gallery at third-floor level; low kitchen wing northern extension'; balustraded grassed podium. Photo: east front loggia arches, balustrade terrace, tile hip, tall chimneys.

## Match decision

Confident named: 39b46c7a v3 score 136.7 point-in-footprint, name 'The Breakers', area 2015.0m2; footprint in frame u-26..29 x v-19..23 includes east loggia arms and west porte-cochere, main block inset documented 250x150ft. Footprint too-big/complex flagged, main documented building modelled.
Chosen GERS 39b46c7a-370b-4d67-a635-779d1f324052 (Overture version 3, score 136.7, dist 0.0m, area 2015.0m2).
Anchor = footprint ring vertex-mean (-71.2981868, 41.4697453), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. Three apparent storeys + fourth masked below cornice, high decked hipped tile roof; eave 15.5m, ridge 20.5m; Overture h13.7 is below documented 4-storey palazzo scale.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Stage 5 — judge fix

Independent judge on stage-3: 3.5/2.5/2.5/3.5/3 = 3.00, verdict HELD,
footprintProblem: too-big (documented main block inset within the footprint, arms/terrace in the remainder). Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: East arms and centre rebuilt as open two-storey arcaded loggias (columns, spandrels, arch voids on a recessed back wall) with a balustraded unroofed gallery deck at third-floor level spanning arms and centre, replacing solid flat-roofed blocks; paired wider windows; coursed rustication bands; bracketed/dentilled cornice; heavily capped chimneys; two-storey semicircular south bay with tangent windows; porte-cochere columns/arch/balustrade.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs, proud glazing, valid wall texture.
Reproducibility: `write_model` is called with `catch_value_error` +
`set_bm_root`, so its out-of-tree path-reporting crash no longer aborts
the run after writing and before the palette is applied; a rerun in the
folder reproduces the candidate exactly (sha256 3e8eec71e041a0a3).
Facade renders: six-view facade/iso sheet rendered from the stage-5
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 7 — re-judge fix

Independent re-judge on stage-5: 3.5/3/3/3.5/3 = 3.20, verdict HELD,
footprintProblem: too-big. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: East loggias now read as dark arched voids recessed behind the columns at both levels: shadowed back wall (new shadow material) with explicit proud trim arch surrounds and near-black arch voids — the archU outward offset had buried the voids behind the back wall, leaving a pale column screen. Gallery rebuilt unroofed and balustraded, not a slab: thin segmented floor deck set back from the balustrade line, dark shadow fascia under its edge, chunky balusters and top/bottom rails on the east edge and both arm-inner sides. End-front cornice brackets added.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m), explicit proud opening
panels on inner/recessed faces where the centroid-outward offset would
bury them, valid wall texture. Reproducibility: standalone rerun of
`sculpt.py` in the folder reproduces `candidate.gltf` byte-for-byte
(sha256 e492786d99173348f9fbdd8b2a0b7ee46a37f36726d25326c6f4566e0025cec8); `rounds/stage-7.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-7
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Stage 9 — re-judge fix

Independent re-judge on stage-7: 3.5/3.5/3.5/3.5/3 = 3.40, verdict HELD,
footprintProblem: too-big. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Gallery deck opened so it reads unroofed in iso: the full-width
pale floor slab is gone, replaced by thin perimeter walkway strips and
arm-top terraces (with deck joints) set back behind a thin balustrade
(thin rails, chunky balusters with open gaps, newel posts, thin shadow
fascia), and a dark recessed void between the arms below walkway level.
Arm end walls fenestrated: outer ends and inner cheeks facing the void
now carry explicit proud arched ground-floor and tall upper windows in
three bays each, with end cornices -- no blank grey arm ends.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs/openings (1.4m; roof quads now
grid-panelized in both directions), explicit proud opening panels on
inner/recessed faces where the centroid-outward offset would bury
them, valid wall texture and glTF structure. Reproducibility:
standalone rerun of `sculpt.py` in the folder reproduces
`candidate.gltf` byte-for-byte (sha256 45dce95520445e45c870fb2640f93dd5a834915b2532c1bc2a852fca5195d957);
`rounds/stage-9.gltf` is that candidate.
Facade renders: six-view facade/iso sheet rendered from the stage-9
candidate and checked against the nomination Section 7 text and photos
before shipping (sheet sha256 cbb8acce526086d836375de18720eac648b0b3993f0b1da76ca58b26fcec0a2d).
Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 71000019 Breakers, The

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000019-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 3.5/2.5/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: East loggia arms render as solid flat-roofed blocks — the signature two-storey arcaded loggias and balustraded gallery do not read as open loggias
footprintProblem: too-big

## Identity / match

Confident named: 39b46c7a 'The Breakers' score 136.7, 2015m2; footprint includes loggia arms/porte-cochere, main block correctly inset to documented ~250x150ft.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: 3 apparent storeys + decked hipped tile roof, chimneys, podium; roof plain and dominant, kitchen wing indistinct.
- Openings: narrow slit windows, rusticated ground floor barely; loggia arches not open voids.
- Features: porte-cochere flat slab, south semicircular bay weak, balustrade minimal, bracketed cornice absent.
- Materials: limestone + red-brown tile plausible. No blank materials.
- Footprint: too-big flagged honestly; inset main block + arms within footprint.

## Fix list (next round)

1. Open east loggias: arched voids both levels + balustraded gallery deck between arms.
2. Widen windows, rustication, bracketed cornice, capped chimneys.
3. Semicircular south bay and porte-cochere arch/columns.

## Independent re-judge — stage-5

Independent critical re-judge (did not sculpt; depth-2). Own z-buffer
facade/iso renders (az 0/90/180/270, iso 45/225) from candidate.gltf in
cache-newport-4/rejudge5/71000019-rejudge5.jpg, scored vs nomination
Section 7 + photos. Candidate sha256 3e8eec71e041a0a3 = rounds/stage-5.gltf
verified; in-folder temp-copy rerun of sculpt.py reproduced candidate
byte-for-byte, palette included (limestone/tile, no blank materials).
README stage-5 account checked against the model. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3.

Re-judge scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: East loggias read as a pale column screen in front of a solid light back wall — no dark arched voids at either level — and the balustraded gallery reads as a solid roof-like slab, not an unroofed gallery between arms
footprintProblem: too-big

- Massing: three apparent storeys + decked hipped tile roof, capped chimneys, podium, semicircular south bay (iso225) and porte-cochere present; roof still plain/dominant, kitchen wing indistinct.
- Openings: paired wider windows and rustication bands improved; loggia arches are not open voids.
- Features: columns/spandrels/gallery deck built, but balustrade is hairline and gallery deck covers the arms like a roof.
- Materials: limestone + red-brown tile plausible and distinct.
- Footprint: too-big honestly flagged; documented main block inset, arms/terrace in remainder.
Fix next: darken/recess loggia back wall with true arch voids both levels, open the gallery (balustrade only, no slab roof read), strengthen bracketed cornice.

## Independent re-judge — stage-7

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az 0/90/180/270 el6, iso 45/225 el28) from
candidate.gltf in cache-newport-4/rejudge7/71000019-rejudge7.jpg, scored
vs nomination Section 7 + photos. Candidate sha256
e492786d99173348f9fbdd8b2a0b7ee46a37f36726d25326c6f4566e0025cec8 =
rounds/stage-7.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Gallery deck reads as a solid pale roof slab in iso 45/225 covering the loggia arms, not an unroofed balustraded gallery between arms; arm end walls remain blank grey (az0/45)
footprintProblem: too-big

- Massing: main limestone block, hipped roof, chimneys, semicircular south bay and east loggia arms read; gallery slab flattens the east massing from above.
- Openings: stage-7 fix verified — east loggias now dark arched voids recessed behind columns at both levels (az90/180, was pale column screen); regular sash elsewhere.
- Features: balustraded gallery rail and dark fascia read facade-on (az90/180), bracketed cornice hinted, porte-cochere present; deck slab and blank arm ends hold this back.
- Materials: pale limestone, red-brown roof, near-black voids separated; no blank materials.
- Footprint: oversize/merged footprint as flagged (too-big), model rooted in it.
Fix next: open the gallery deck (narrow/set-back floor, visible void between arms, chunkier balustrade), fenestrate arm end walls.

## Independent re-judge — stage-9

Independent critical re-judge (did not sculpt; depth-2). Own per-pixel
z-buffer facade/iso renders (az0/90/180/270 el6, iso45/225 el28; az =
camera compass bearing) from candidate.gltf in
cache-newport-4/rejudge9/71000019-rejudge9.jpg, scored vs nomination
Section 7 + photos. Candidate sha256
45dce95520445e45c870fb2640f93dd5a834915b2532c1bc2a852fca5195d957 =
rounds/stage-9.gltf verified; cache-copy rerun of sculpt.py reproduced
candidate byte-for-byte. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Roof and cornice remain plain against the photographed decked tile hip and elaborate bracketted cornice, and the kitchen wing/podium are indistinct — simplification, not a wrong-form defect
footprintProblem: too-big

- Massing: three apparent storeys, decked hipped tile roof, capped chimneys, semicircular south bay and east loggia arms read; stage-9 gallery verified unroofed in iso45/225 — perimeter walkways and arm-top terraces around a dark recessed void between the arms, no solid slab.
- Openings: east loggias are dark arched voids recessed behind columns at both levels (az90/180); regular sash elsewhere; arm end walls now fenestrated in three bays, arched below and tall above (az0/iso225), no blank grey ends.
- Features: balustraded gallery with open baluster gaps and rails on the east edge and arm-inner sides, porte-cochere, rustication bands, capped chimneys; balustrade and cornice brackets are thin at render scale.
- Materials: pale limestone, red-brown tile roof and near-black loggia voids separated; no blank materials.
- Footprint: oversize footprint as flagged (too-big, includes loggia arms/terraces), documented main block inset and model rooted in it.
