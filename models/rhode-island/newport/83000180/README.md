---
nrhp_ref: '83000180'
name: Mawdsley, Capt. John, House
state: rhode-island
county: Newport
city: Newport
address: 228 Spring St.
gers_id: 8aea6324-9dbf-42e7-ba6a-4530d563824b
overture_version: 3
status: held
lon: -71.3115654
lat: 41.4843653
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000180
sculpt: sculpt.py
anchor:
  lon: -71.3115654
  lat: 41.4843653
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000079f71109f0d351c0bfa0e0bdfebd4440ebc9fca3efd351c04dc5217601be444067e20cb4f1d351c07c2f192202be4440c06f8d19f2d351c09b0c7d66ffbd4440970d219df0d351c08f4a56eafebd4440fc485ba6f0d351c0a12b11a8febd444073f22213f0d351c07e834078febd444079f71109f0d351c0bfa0e0bdfebd4440
  bbox:
  - -71.3116516
  - 41.4843283
  - -71.3115015
  - 41.4844401
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest-footprint match; identity unsure-match,
  provisional
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest-footprint match; identity unsure-match,
    provisional
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 424ecbc2-2500-4ae1-bfcf-8cd974b2c76e
  rejudge_agent: fc541eaf-813d-47d2-b1e5-748e25a15d34
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000180 — Mawdsley, Capt. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `84eb1052e9df876547352ab46856fc50fc1432ddbaf0e0984bd840e341ac1300`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'two-and-one-half-story, five-bay-wide, clapboarded house capped by a gable-on-hip roof... rests on a fieldstone foundation and faces west'; c.1750-60 shell incorporating c.1680 rear house, two brick interior chimneys, 'modillion-and-dentil cornice, broken-out above the second-story windows, and panelled corner boards'; front 'two triangularly-pedimented dormers, flanking a middle dormer with broken-scroll pediment'; doorway c.1795 'leaded fanlight... broken pediment supported on applied, fluted columns', marble front steps, eight-panelled door. Photos are interiors (parlor/stair), exterior from text.

## Match decision

Assumptive: nearest candidate 8aea6324 v3 score 25.6, dist 14.4m, area 102.7m2 (<=25m convergence, no name/address evidence in Overture); next candidates 24.3/15.7m and 23.3/16.7m are similar houses, so identity is flagged unsure-match, not confident. Plan 12.6x12.4m fits a five-bay 2.5-storey house with rear section.
Chosen GERS 8aea6324-9dbf-42e7-ba6a-4530d563824b (Overture version 3).
Anchor = footprint ring vertex-mean (-71.31156544, 41.48436531), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; 2.5 storeys: eave 6.8m, gable-on-hip ridge 10.2m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 2.9, HELD)

Full pedimented dormer bodies with visible sash at the eave (triangular side dormers, broken-scroll centre with finial), true intersecting gable-on-hip without the blank clerestory band (thin gable-base cornice only), brick-red chimneys, grey-brown fieldstone foundation, sash muntin bars. Identity CRITICAL/unsure kept: assumptive nearest footprint only, unsure-match flag retained, no publishable claim, no GERS/footprint/anchor change.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `6c4a9ce08c8fddddb427306e75c01f2c08c02607692f9ef47331387c04470750`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.3, HELD)

Openings/features polished: lintels and sills on all five front bays both floors, leaded-fanlight radial bars, eight-panel door divisions, dormer sash bars, panelled corner-board grooves, side sash bars matching front regularity. Identity UNSURE kept: assumptive nearest footprint among similar houses, unsure-match flag retained, no GERS/footprint/anchor change.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `df6eb2d96302f73fa549e59b1a7ca6917315a673535bd5f02308a6ffc19a4d1d`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Judge reviews

# Judge review — 83000180 Mawdsley, Capt. John, House

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/83000180.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Identity CRITICAL/unsure: assumptive nearest footprint only (score 25.6, 14.4m, no name/address in Overture; next candidates 24.3/15.7m and 23.3/16.7m are similar houses). Plan 12.6x12.4m is plausible for the documented five-bay 2.5-storey house but does not discriminate between neighbours; identity is NOT confirmed. Photos are interiors, so no exterior photo check is possible.

footprintProblem: unsure-match

Assessment: West front reads five-bay with central broken-pediment door, fanlight, columns and steps; modillion cornice band and panelled corner boards present. Two chimneys are white/trim, not documented brick; fieldstone foundation renders near-black. Clapboard colour plausible; panelization diagonals faint; glazing proud, dark and regular, windows rather tall/narrow.

Largest discrepancy: Unconfirmed identity on an assumptive match, compounded by the gable-on-hip reading: the upper gable sits on a blank clerestory-like band above the hip, and the three signature dormers are tiny caps sunk into the hip slope with barely visible glazing.

Final scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 2.0 (mean 2.9)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Confirm identity by address/parcel evidence before any publishable claim; keep unsure-match flag until then.
- Rebuild gable-on-hip as a true intersecting gable over the hip without the blank band; enlarge dormers to full pedimented dormer bodies (triangular flanks, broken-scroll centre) with visible sash.
- Brick-red chimneys; grey-brown fieldstone foundation instead of near-black accent.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `6c4a9ce08c8f`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/83000180.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Three full pedimented dormer bodies with sash now read on the front (triangular sides, broken-scroll centre), gable-on-hip no longer sits on a blank clerestory band, brick chimneys and fieldstone foundation read. Five-bay rhythm regular, no X-shard regression. Exterior judged from text; photos are interiors.

Largest discrepancy: Unconfirmed identity remains: assumptive nearest footprint among similar houses, so footprint fit cannot reach the pass bar despite the improved model.

footprintProblem: unsure-match

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `df6eb2d96302`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/83000180.png, compared against nomination Section 7
text (photos are interiors). Category order: massing/roof, openings/bays,
features, materials/color, footprint fit. Systemic checks: explicit
baseColorFactor on every material, valid clapboard texture kind, brick chimneys,
fieldstone foundation in stone tones, panelized walls/roofs, proud subdivided
glazing — all verified.

Assessment: Stage-7 polish verified on the west front: lintels/sills on all five
bays both floors, fanlight radial bars, eight-panel door, dormer sash bars and
corner-board grooves read; three pedimented dormers and gable-on-hip remain
correct. Side sash still tall dark slabs with sparse bars. Identity-held
override stands (assumptive match): even a PASS would ship held-shipped.

Largest discrepancy: Unconfirmed identity on an assumptive nearest footprint among similar houses; footprint fit cannot reach the pass bar however good the model.

footprintProblem: unsure-match

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3

Verdict: HELD

Further iteration (stage-9): not worthwhile — identity-capped, model polish is diminishing; confirm identity by address/parcel evidence instead.
