---
nrhp_ref: '89001219'
name: President's House, Naval War College
state: rhode-island
county: Newport
city: Newport
address: Naval Education and Training Center, Coasters Harbor Island
gers_id: 98784a8c-e4ad-40e2-92f2-fdc21f9104bc
overture_version: 1
status: held
lon: -71.3273716
lat: 41.5077613
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001219
sculpt: sculpt.py
anchor:
  lon: -71.3273716
  lat: 41.5077613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002b000000b3035372f3d451c05b99f04bfdc04440e94a5f63f2d451c09c5a6c49fdc044407e0a3664f2d451c05b295f2bfcc0444025f0e258f2d451c0a3c1b7fafbc04440669a5544f2d451c0fc96efcffbc0444037e8a628f2d451c0e4260fb0fbc044408ab8ef07f2d451c085f0c39cfbc0444043ad69def1d451c032f26899fbc04440252191b6f1d451c067a906abfbc04440e4310395f1d451c0fc96efcffbc0444025dc7580f1d451c00e02e1f9fbc044400162b774f1d451c0c669882afcc044400162b774f1d451c0fcd86eccfcc044400d839e72f1d451c0595f6e4100c1444090ba42c4f2d451c083de1b4300c14440fbfa6bc3f2d451c082aad1ab01c144409002fa33f2d451c082aad1ab01c14440c6a28e33f2d451c082ec50a802c14440899bae82f3d451c0ab6bfea902c1444054fb1983f3d451c0d5d63ed301c1444036278aebf3d451c06a9615d401c144400087f5ebf3d451c011514cde00c14440cafacdc4f4d451c03bd0f9df00c14440cafacdc4f4d451c09b20ea3e00c14440a6214f37f5d451c030e0c03f00c14440a6214f37f5d451c047c66af3ffc044403bf59210f6d451c0714518f5ffc044400555fe10f6d451c0cb90195effc04440e14d6d5ff6d451c0cb90195effc04440e14d6d5ff6d451c030140bd7fec04440acadd85ff6d451c02b57d350fec04440edfb2603f6d451c02b57d350fec04440b85b9203f6d451c043b34698fdc044407198c349f5d451c0aef36f97fdc044403bf82e4af5d451c0495c1146fdc044408365112ff4d451c01fdd6344fdc044404dc57c2ff4d451c0b44016fdfcc04440f47c1700f4d451c0b44016fdfcc04440bfdc8200f4d451c0c6c5ac72fcc04440efd6e88bf3d451c09d46ff70fcc0444024777d8bf3d451c0d287d3eefcc044407d63be72f3d451c0d287d3eefcc04440b3035372f3d451c05b99f04bfdc04440
  bbox:
  - -71.3275375
  - 41.5076782
  - -71.3272368
  - 41.5078938
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; provisional Quarters AA identification; identity provisional
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; provisional Quarters AA identification; identity provisional
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 424ecbc2-2500-4ae1-bfcf-8cd974b2c76e
  rejudge_agent: fc541eaf-813d-47d2-b1e5-748e25a15d34
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001219 — President's House, Naval War College

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `1c1c6b965135958fc39d8e2ce3921ab10c943fd4a5da5fe95cc9f8c84f716e7c`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'imposing two-story, wood frame, Colonial Revival... south (front) elevation five bays; 2/2 double-hung windows with shutters; built-up wood cornice and colossal order pilasters, four gable pedimented dormers flank central swans-neck pedimented dormer; gable roof, two brick chimneys symmetrically positioned'; 'kitchen ell north, closed-in porch west, enclosed entranceway south, large glazed conservatory east' with semicircular south end; porte cochere added 1956. Photo 1 south front confirms white five-bay facade, five dormers, curved east conservatory, west porch, porte cochere.

## Match decision

Provisional reassignment: top candidates 2decfe1e 39.5/0.5m area 24.5m2 and ee07742d 37.9/2.1m area 57.4m2 are fragments north of the house, rejected as too small for the documented substantial residence. Reassigned from wider pool to 98784a8c v1 named 'Quarters AA', area 327.5m2, edge 7.3m from NRHP point, plan incl. east conservatory curve, west porch and north ell matching nomination; flagged provisional/one-of-several.
Chosen GERS 98784a8c-e4ad-40e2-92f2-fdc21f9104bc (Overture version 1).
Anchor = footprint ring vertex-mean (-71.32737164, 41.50776128), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Two storeys eave 7.4m, gable ridge 11.0m, chimneys above.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.1, HELD)

Full dormer bodies with sash at photo scale (four pedimented + central swan's-neck with scrolls/urn), shutters on the south front, brick chimneys, stronger cornice/colossal pilasters with capitals, ell/porch/conservatory openings detailed. Provisional Quarters AA reassignment kept, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `3a60540ef132d22ce15ee010ad0316d754dcb0cbfab9a9494ff66e9f84b1ad86`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.4, HELD)

Dormers/shutters polished: sash bars on all five dormers (four pedimented + central swan's-neck), shutter louvre slats on both south floors, conservatory and west-porch glazing divisions, north ell shutters and stone foundations for ell/porch. Provisional Quarters AA reassignment kept, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `13630cc6be095989694dda4fe2e518df0ed56c25727565cf70c8605063917e1d`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Judge reviews

# Judge review — 89001219 President's House, Naval War College

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/89001219.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Provisional reassignment to named 'Quarters AA' footprint (327.5m2, edge 7.3m from NRHP point) after rejecting two tiny fragments (24.5/57.4m2) north of house. Plan incl. east conservatory curve, west porch, north ell converges with nomination/Photo 1, but reassignment remains provisional, hence FP capped at 3.0.

footprintProblem: one-of-several

Assessment: Five-bay south front, colossal pilasters faintly present, curved east conservatory and porte-cochere present; shutters absent; chimneys white not brick; kitchen ell largely blank. White Colonial Revival colour correct; glazing proud/dark/regular.

Largest discrepancy: Signature dormers fail: four gable dormers + central swan's-neck dormer render as tiny triangular caps sunk in the roof with no dormer bodies or sash, against Photo 1's prominent dormer row.

Final scores: massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 3.0 (mean 3.1)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Build full dormer bodies with pediments (swan's-neck centre) and sash at photo scale.
- Add shutters, brick chimneys, stronger cornice/pilasters; detail ell/porch openings.
- Keep provisional flag until Quarters AA identity is corroborated independently.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `3a60540ef132`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/89001219.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Four pedimented dormers plus central swan's-neck dormer now have full bodies/sash at photo scale, shutters articulate both south floors, brick chimneys, cornice and colossal pilasters read. Bay rhythm regular.

Largest discrepancy: Provisional Quarters AA reassignment / one-of-several complex keeps footprint fit at 3.0; ell, porch and conservatory remain simplified beside the strong south front.

footprintProblem: one-of-several

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `13630cc6be09`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/89001219.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid clapboard texture kind, brick chimneys, stone foundations,
panelized walls/roofs, proud subdivided glazing — all verified.

Assessment: Dormer sash bars, shutter louvres on both south floors and
conservatory/porch glazing divisions verified; five-dormer south front remains
strong. Rear elevation and kitchen ell are still near-blank, the east
conservatory's semicircular end reads as flat glazing, colossal pilasters are
faint and shutters merge with glazing into wide dark blocks. Identity-held
override stands (provisional Quarters AA): even a PASS would ship held-shipped.

Largest discrepancy: Provisional Quarters AA reassignment, with rear/ell elevations and the curved conservatory still simplified beside the strong south front.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4

Verdict: HELD

Further iteration (stage-9): not worthwhile — identity-capped by the provisional reassignment; remaining model polish is diminishing.
