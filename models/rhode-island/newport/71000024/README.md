---
nrhp_ref: '71000024'
name: Lucas--Johnston House
state: rhode-island
county: Newport
city: Newport
address: 40 Division St.
gers_id: 91123e7a-c230-456f-9af0-ce7c82364f7a
overture_version: 3
status: held
lon: -71.3122642
lat: 41.488598
eave_height_m: 6.8
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000024
sculpt: sculpt.py
anchor:
  lon: -71.3122642
  lat: 41.488598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000080f10c1afad351c0fad2db9f8bbe444008b53a94fcd351c08f1ce90c8cbe444079115c9bfcd351c0308a79b18bbe444096b43dd5fcd351c02a858abb8bbe444085bc7905fdd351c06000e14389be4440671998cbfcd351c06605d03989be4440795677d1fcd351c0a86a27ef88be4440f1924957fad351c013211a8288be444080f10c1afad351c0fad2db9f8bbe4440
  bbox:
  - -71.3123182
  - 41.4885409
  - -71.31214
  - 41.488649
publishable: false
held_reason: assumptive match, plan-size convergence; identity provisional
footprint_problem: none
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
  held_reason: assumptive match, plan-size convergence; identity provisional
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: e95a5f4d-50ec-412d-959e-aad8fc6a85d3
  rejudge_agent: fc4b8fed-85c5-4a8b-a855-6d73e159c412
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000024 — Lucas--Johnston House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge fix). Stage-5 = candidate (sha256 56087a1e5c9a7eaa), verified standalone
from the folder: rerunning `sculpt.py` reproduces `candidate.gltf`
byte-for-byte, palette included. Rendered facade-facing (az 0/90/180/270
plus iso 45/225) and compared with the nomination photos.
**Held, awaiting independent re-judge; no stage-5 score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1713/1737: 'house is now square in appearance and has a gable-on-hip roof'; 'on the west, Ionic pedimented doorway and a modillion cornice composed of flat blocks which break out around the windows'; four-over-four rooms, central hallway between two chimneys, east chimney 12'6x11ft base, ceilings 8'9/7'10, rooms 14x16 to 16x21ft. Plat/first-floor plan in Photos PDF: house ~38x40ft at Division (west) / Mary (north) corner, entrance steps west to Division, garden south, driveway east.

## Match decision

Assumptive flagged: top candidate 91123e7a v3 score 34.5, dist 5.5m, area 142.2m2, margin small over east neighbour 13801cce (31.5, 96.1m2). Chosen by size/plan convergence: documented ~38x40ft plan = ~141m2 exactly matches chosen footprint; east candidate too small for four-over-four spacious rooms. Published coords 41.48861,-71.31250 fall in Division St west of chosen footprint.
Chosen GERS 91123e7a-c230-456f-9af0-ce7c82364f7a (Overture version 3, score 34.5, dist 5.5m, area 142.2m2).
Anchor = footprint ring vertex-mean (-71.3122642, 41.4885980), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. Two storeys (ceilings 8'9in + 7'10in) + garret under gable-on-hip; eave 6.8m, ridge 10.8m; Overture h6.2 close to eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Stage 5 — judge fix

Independent judge on stage-3: 3/3/3/3/3.5 = 3.10, verdict HELD,
footprintProblem: none (identity assumptive, flagged). Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Gable-on-hip rebuilt as one coherent roof (side slopes to a ridge, end hip slopes truncated by small gablets, triangular hip cheeks closing every corner; no floating slab); invented dormers removed -- exterior evidence is Section 7 plus plat/floor plans only, so no unevidenced features are modelled; brick chimneys/foundation as a signature material with pale caps; narrower sash proportions; modillion cornice on both ends.
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs, proud glazing, valid wall texture.
Reproducibility: `write_model` is called with `catch_value_error` +
`set_bm_root`, so its out-of-tree path-reporting crash no longer aborts
the run after writing and before the palette is applied; a rerun in the
folder reproduces the candidate exactly (sha256 56087a1e5c9a7eaa).
Facade renders: six-view facade/iso sheet rendered from the stage-5
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 71000024 Lucas--Johnston House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000024-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 3/3/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Gable-on-hip roof planes are disjoint with a floating slab behind the chimneys; dormers are invented (no exterior photo, plans only)
footprintProblem: none

## Identity / match

Assumptive identity accepted with flag: 91123e7a score 34.5, 142.2m2 = documented ~38x40ft plan exactly; east neighbour 96.1m2 too small for four-over-four rooms. Margin small, identity provisional.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: square two-storey block, gable-on-hip intended, two chimneys oversize/dark.
- Openings: regular sash, oversize; west front hierarchy ok.
- Features: Ionic pedimented west doorway, modillion cornice present; dormers unevidenced.
- Materials: pale clapboard/dark roof plausible, invented tones labelled. No blank materials. Exterior judged from Section 7 + plans only (Photos PDF is plat/floor plans).
- Footprint: size/plan convergence exact.

## Fix list (next round)

1. Rebuild gable-on-hip as one coherent roof; remove or evidence dormers.
2. Scale chimneys (east 12'6x11ft base documented, but caps/slabs too dark/heavy); sash proportions.

## Independent re-judge — stage-5

Independent critical re-judge (did not sculpt; depth-2). Own z-buffer
facade/iso renders (az 0/90/180/270, iso 45/225) from candidate.gltf in
cache-newport-4/rejudge5/71000024-rejudge5.jpg, scored vs nomination
Section 7 + plat/floor plans only (Photos PDF has no exterior photo;
identity assumptive/plans-only as flagged). Candidate sha256
56087a1e5c9a7eaa = rounds/stage-5.gltf verified; in-folder temp-copy
rerun of sculpt.py reproduced candidate byte-for-byte, palette included
(brick chimneys/foundation, no blank materials). README stage-5 account
matches the model. Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Gable-on-hip gablets are subtle enough that iso views read almost as a plain hip roof, and both brick chimneys remain heavy (east chimney mass is documented, caps pale)
footprintProblem: none

- Massing: square two-storey block under one coherent gable-on-hip roof — side slopes to ridge, end hips truncated by small gablets with triangular cheeks, no floating slab, no disjoint planes.
- Openings: regular narrower sash, west front hierarchy; invented dormers removed, none present in any view (correct for plans-only evidence).
- Features: Ionic pedimented west doorway with steps, modillion cornice breaking around windows on both ends.
- Materials: pale clapboard, dark roof, white trim, brick chimneys/foundation plausible and labelled inference.
- Footprint: ~38x40ft documented plan matches chosen footprint area; identity remains assumptive/provisional (small margin) as flagged, exterior judged from text + plans only.
