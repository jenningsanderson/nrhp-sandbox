---
nrhp_ref: '71000022'
name: Gale, Levi H., House
state: rhode-island
county: Newport
city: Newport
address: 89 Touro St.
gers_id: e19eadf8-92eb-4a02-883c-a64af0e7c019
overture_version: 3
status: finished
lon: -71.3121236
lat: 41.4891456
eave_height_m: 10.5
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000022
sculpt: sculpt.py
anchor:
  lon: -71.3121236
  lat: 41.4891456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010b22c98f8d351c06a15fda199be44403474a213f8d351c062d0532e9ebe4440afb7280efbd351c0de61c90b9fbe44405c71169bfbd351c01c30fe6c9abe444010b22c98f8d351c06a15fda199be4440
  bbox:
  - -71.3122318
  - 41.4890635
  - -71.3120164
  - 41.4892287
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b67585b1-10ea-45f7-85ea-37b5e3dd4975
  judge_agent: 5db6a314-3ceb-4da9-9637-d0c1161f646a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000022 — Gale, Levi H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 f649f0914573b7cc), verified standalone from the folder.
Rendered facade-facing and compared with the nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1833-35 Russell Warren Greek Revival: 'frame building, fifty feet square... two-and-one-half storeys high with a hipped monitor roof. (The monitor is actually cruciform in plan... three-bay panelled and windowed attics... at the eaves-line of each facade)'; 'horizontal boarding with deeply grooved joints'; 'rusticated pilasters at the corners; five-bay facades on two adjoining sides (north and east)... four Corinthian pilasters on each'; 'deep entablature'; 'centred one-storey entrance porch with Corinthian columns' on each principal facade; moved 1925 onto 'much higher foundation'. Photos: white clapboard cube, pilastered fronts, monitor attic, raised dark basement, porches.

## Match decision

REASSIGNED provisional: top candidates 78c1cfbd (38.6, 470.5m2 merged/other) and a70db198 (37.8) REJECTED - neither is the documented 50ft-square cube. Chosen named 'Levi H. Gale House' e19eadf8 v3 score 36.1, dist 21.5m, area 240.3m2, 15.8x15.6m square incl. porches (50ft=15.2m), at Division/Touro corner opposite Touro Synagogue, published coords 41.48944,-71.31222. NRHP point falls NE among neighbouring buildings.
Chosen GERS e19eadf8-92eb-4a02-883c-a64af0e7c019 (Overture version 3, score 36.1, dist 21.5m, area 240.3m2).
Anchor = footprint ring vertex-mean (-71.3121236, 41.4891456), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor on every material,
   panelized walls/roofs (~1.1-1.6m), opening planes proud of walls,
   coherent dark glazing grids. 2.5 storeys on high foundation (moved 1925, slope of Touro St) + cruciform monitor attic; eave 10.5m, monitor top 14m; Overture h6.4 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; statuary/urns are simplified masses. Held, publishable
false, awaiting independent judge.

## Judge reviews

# Judge review — 71000022 Gale, Levi H., House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-newport-4 and own facade/iso renders
`cache-newport-4/judge-renders/71000022-judge.jpg` (az 0/90/180/270/45/225,
painter/z-buffer from candidate.gltf). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Candidate sha256 = rounds/stage-3.gltf verified;
sculpt.py/README/rounds stage-1..3 all present. Standalone sample
(71000022, out-of-tree copy): geometry buffer byte-identical to candidate,
but wall/trim material factors differ on rerun and write_model crashes on
out-of-tree path reporting after writing — candidate materials judged as-is,
rerun does not exactly reproduce candidate palette.

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Pilasters/entablature too faint and chimneys are dark grey slabs; monitor roof junction is messy in iso
footprintProblem: none

## Identity / match

Identity accepted explicitly: chosen named 'Levi H. Gale House' e19eadf8, 240.3m2, 15.8x15.6m square incl porches = documented 50ft-square cube at Division/Touro; top candidates (38.6 merged 470.5m2) correctly rejected. The square e19eadf8 footprint is Gale's — Touro Synagogue's earlier claim on it was wrong. NRHP point falls NE among neighbours.

## Per-category justification (massing/openings/features/materials/footprint)

- Massing: 2.5-storey cube on high foundation, hipped roof to cruciform monitor attic — signature form correct.
- Openings: five-bay principal facades, monitor three-bay attics; windows slightly oversize.
- Features: centred Corinthian porches on two fronts, corner pilasters hinted, deep entablature weak.
- Materials: white/pale clapboard, dark basement/roof plausible. No blank materials in candidate.
- Footprint: square plan exact.

## Fix list (next round)

1. Strengthen rusticated corner pilasters + deep entablature; brick chimneys.
2. Clean monitor/hip junction; grooved horizontal boarding tone.
