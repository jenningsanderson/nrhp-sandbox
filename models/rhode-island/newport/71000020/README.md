---
nrhp_ref: '71000020'
name: Clarke Street Meeting House
state: rhode-island
county: Newport
city: Newport
address: 13-17 Clarke St.
gers_id: 84eb9c91-5442-4ce7-9824-217d20495919
overture_version: 3
status: finished
lon: -71.3137624
lat: 41.4892683
eave_height_m: 8.0
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000020
sculpt: sculpt.py
anchor:
  lon: -71.3137624
  lat: 41.4892683
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000aac18fc511d451c03e5695229ebe4440802bd9b111d451c03687b542a2be4440263cfc9012d451c09bc2ef4ba2be4440741e5f8c12d451c01e876643a3be4440e3c798bb16d451c0ee30dc6fa3be4440cb85cabf16d451c0b965d185a2be4440a7f1666817d451c0f4215e8da2be44403bc8467b17d451c097e315889ebe4440a75027ea16d451c085a636829ebe4440b98d06f016d451c0e53ede509dbe4440bb29e5b512d451c0159568249dbe4440080c48b112d451c0a391cf2b9ebe4440aac18fc511d451c03e5695229ebe4440
  bbox:
  - -71.3139332
  - 41.4891706
  - -71.31358
  - 41.4893627
publishable: true
held_reason: null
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
  held_reason: null
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: e95a5f4d-50ec-412d-959e-aad8fc6a85d3
  rejudge_agent: fc4b8fed-85c5-4a8b-a855-6d73e159c412
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000020 — Clarke Street Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge fix). Stage-5 = candidate (sha256 61f76beeaa838ebb), verified standalone
from the folder: rerunning `sculpt.py` reproduces `candidate.gltf`
byte-for-byte, palette included. Rendered facade-facing (az 0/90/180/270
plus iso 45/225) and compared with the nomination photos.
**Held, awaiting independent re-judge; no stage-5 score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1735 Cotton Palmer: '62 feet long 42 broad 26 between joints with a proper and proportionate spire'; 'simple, gabled, clapboarded rectangle with a tower and spire partially indented in the east gable end'; seven bays along sides, four in ends, entrance originally north side. 1847 Central Baptist: 'lengthening the house to ninety-three feet and enclosing the tower in the body of the church... added Greek Revival exterior detail... spire remained... wings added 1874-75... spire taken down in 1946'. Photos: pedimented Greek Revival east front to Clarke St, square tower stage above roof with small finial, tall sash side windows, clapboard, stone base.

## Match decision

REASSIGNED provisional: top candidate d1907ab0 'JPT Film & Events Center' (score 90, point-in, 530.4m2) REJECTED - same footprint also point-claimed by Newport Artillery Armory 72000029 (23 Clarke St); it is the theatre building north at Touro corner, not the meeting house (13-17 Clarke) nor the armory (Artillery Company museum footprint further south in pool). Chosen 84eb9c91 v3 'Central Baptist Church' score 29.6, dist 35.4m, area 541.6m2: Central Baptist is the meeting house's documented 1847-1950 name/owner, plan 29x21m = lengthened 93ft house + wings, between JPT (north) and armory (south) on Clarke St, published coords 41.48944,-71.31417 / 15 Clarke St. NRHP point is misplaced north into JPT.
Chosen GERS 84eb9c91-5442-4ce7-9824-217d20495919 (Overture version 3, score 29.6, dist 35.4m, area 541.6m2).
Anchor = footprint ring vertex-mean (-71.3137624, 41.4892683), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. Original spec 62x42ft, 26ft between joints; lengthened to 93ft 1847, tower enclosed, spire taken down 1946 - modelled as photographed: gable eave 8m, square tower stage + truncated spirelet to 15.5m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Stage 5 — judge fix

Independent judge on stage-3: 3.5/3/3.5/3.5/3.5 = 3.40, verdict HELD,
footprintProblem: none. Largest discrepancy and fix list in `JUDGE.md`
(unchanged by this round). Identity/GERS/footprint/anchor unchanged.

Fixes: Side wings lowered and shortened to the west portion with lean-to roofs below the sash, so east tall windows stand clear and west bays read as single tall sash above the wing roof (no wing clips a window); tower rebuilt as a square dark-shingled stage with flat cap, corner pinnacles and a small octagonal spire/finial as photographed, replacing the pyramid cap; east-front door/window hierarchy (side doors with entablatures, tall centre window, pediment outline).
Systemic: explicit signature colours with `baseColorFactor` on every
material, panelized walls/roofs, proud glazing, valid wall texture.
Reproducibility: `write_model` is called with `catch_value_error` +
`set_bm_root`, so its out-of-tree path-reporting crash no longer aborts
the run after writing and before the palette is applied; a rerun in the
folder reproduces the candidate exactly (sha256 61f76beeaa838ebb).
Facade renders: six-view facade/iso sheet rendered from the stage-5
candidate and checked against the nomination Section 7 text and photos
before shipping. Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 71000020 Clarke Street Meeting House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000020-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Side wings render as long lean-tos cutting across the tall side windows; tower cap is a pyramid hip vs photographed square stage with small spire/finial
footprintProblem: none

## Identity / match

REASSIGNED identity accepted explicitly: chosen 84eb9c91 'Central Baptist Church' (the meeting house's documented 1847-1950 name), 541.6m2, 29x21m = 93ft lengthened house + wings, between JPT north and Armory south on Clarke St. Top candidate d1907ab0 'JPT Film & Events Center' (90, 530.4m2) correctly rejected — theatre at Touro corner, also claimed by Armory 72000029; chosen footprint is NOT the Armory/JPT footprint. NRHP point misplaced north.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: gabled clapboard rectangle, pedimented Greek Revival east front, enclosed tower stage; proportions credible.
- Openings: tall sash but stacked/over-tall on east front, side upper windows clipped by wing roofs.
- Features: pilasters, pediment, stone base, steps; spire reduced to nub (photo shows small spire still present).
- Materials: pale clapboard, dark roof, trim — plausible. No blank materials.
- Footprint: plan matches lengthened house+wings.

## Fix list (next round)

1. Lower/shorten side wings so tall side windows clear them; single tall sash per bay.
2. Square tower stage with small spire/finial as photographed, not pyramid cap.
3. East-front door/window hierarchy per photo.

## Independent re-judge — stage-5

Independent critical re-judge (did not sculpt; depth-2). Own z-buffer
facade/iso renders (az 0/90/180/270, iso 45/225) from candidate.gltf in
cache-newport-4/rejudge5/71000020-rejudge5.jpg, scored vs nomination
Section 7 + photos. Candidate sha256 61f76beeaa838ebb = rounds/stage-5.gltf
verified; in-folder temp-copy rerun of sculpt.py reproduced candidate
byte-for-byte, palette included (no blank materials). README stage-5
account matches the model. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Tower stage renders near-black with a tall sash window vs photographed lighter clapboard stage with louvred openings, and the spire/finial is squat where photos show a slender spire
footprintProblem: none

- Massing: gabled clapboard rectangle, pedimented Greek Revival east front, square tower stage above ridge; side wings now lowered/shortened to the west portion.
- Openings: tall east sash stand clear of wing roofs, single tall sash per west bay above lean-to, east door/window hierarchy (side doors, tall centre window) reads.
- Features: pilasters, pediment outline, stone base, steps, corner pinnacles and small octagonal spire/finial present (spire proportions the weak point above).
- Materials: pale clapboard, dark roof, light trim plausible; tower stage too dark.
- Footprint: lengthened 93ft house + wings plan matches chosen footprint; reassigned identity remains provisional as flagged in README.
