---
nrhp_ref: '97001276'
name: Bell, Isaac, Jr., House
state: rhode-island
county: Newport
city: Newport
address: 70 Perry St.
gers_id: 3c6a3857-bae7-4a80-889d-4a3612c313a0
overture_version: 3
status: finished
lon: -71.3091891
lat: 41.4794402
eave_height_m: 9.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001276
sculpt: sculpt.py
anchor:
  lon: -71.3091891
  lat: 41.4794402
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000270000002f2f6585c7d351c0064f7c105dbd4440f344c659c7d351c0641d33f55fbd444082a3891cc7d351c0e19a3bfa5fbd4440ca24d9d9c6d351c04c37894160bd444065bb8cacc6d351c04cc1bfad60bd444029ffffa4c6d351c0933f733161bd44405fb69db6c6d351c033c170ae61bd4440a6d82cf2c6d351c0d4145c0762bd44407cb5a338c7d351c02741c92e62bd4440fe9e58a7cad351c0cec7b5a162bd4440a484059ccad351c086e7a56263bd4440f793313eccd351c0e54b039a63bd4440919d126bccd351c04089cf9d60bd444033e02c25cbd351c0995e077360bd4440d4d7f335cbd351c02eae4c535fbd4440f2c28cdfcad351c0a0f364485fbd4440a4f732f6cad351c0dcb529c35dbd4440b0462c18cbd351c0593332c85dbd4440094a7611cbd351c06bfa473a5ebd4440628f3f07ccd351c0172aff5a5ebd44408609fe12ccd351c0b80d59935dbd4440fd0eeac7cbd351c0be1248895dbd44402daa8fd1cbd351c048e2e5e95cbd4440b63176c2cbd351c00092448a5cbd4440a4c68498cbd351c05a396a3b5cbd4440c2c82654cbd351c00c12ec095cbd444021a34d1fcbd351c0d1cb28965bbd4440d408a293cad351c09c148b845bbd44403feda64acad351c0366387e75bbd44400a360939cad351c09c429da85bbd444075482014cad351c0e3daf5775bbd4440ce1d58e9c9d351c0b328475c5bbd444087b6ad77c9d351c03cb02d4d5bbd44408d8d8a49c9d351c042e32e675bbd44406f01b221c9d351c0544e20915bbd4440d50eda06c9d351c09038bfbc5bbd444041b4fbfac6d351c0e3daf5775bbd44408e7f55e4c6d351c07d9983fb5cbd44402f2f6585c7d351c0064f7c105dbd4440
  bbox:
  - -71.3093517
  - 41.4793488
  - -71.3089993
  - 41.4796021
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
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 424ecbc2-2500-4ae1-bfcf-8cd974b2c76e
  rejudge_agent: fc541eaf-813d-47d2-b1e5-748e25a15d34
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving; shared GERS
    grouped in index
---

# 97001276 — Bell, Isaac, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `cff1b6f7792dff77b6b76adeb06c73628c0a0f86731649e3dbabd09f96e28141`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

NHL nomination: 'built 1881-83 McKim, Mead and White, Shingle Style; red brick first floor, upper floors shingles in wave and diamond patterns; sweeping gables, small-paned windows with stylized fan motifs; Bellevue Ave (east) facade first-and-second-floor porches with slender bamboo supports; main entrance brackets fanciful dolphins; south semi-circular two-story tower; east facade pair of large third-story gables; north one great gable, diamond-pattern shingles; west two dominant gables; granite foundation; porch along south and east, shingled porch roof seamless to rooftop'. Photos: east elevation c.1930 pair of gables/round NE porch, and 1973 NW view south porch, round tower, tall chimney.

## Match decision

Chosen 3c6a3857 v3 score 137.1 point-in-footprint + polygon-overlap 1.00, named 'Isaac Bell House', area 560.3m2. Same GERS/footprint/address as 72000022 Bell, Isaac, House: shared footprint noted, this model sculpted on 97001276 (NHL) nomination evidence alone, one-of-several.
Chosen GERS 3c6a3857-bae7-4a80-889d-4a3612c313a0 (Overture version 3).
Anchor = footprint ring vertex-mean (-71.30918914, 41.47944017), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Three storeys eave 9.2m, gables 14.2m, tall chimneys above; Overture h6.1 rejected as porch/mean.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.2, HELD)

Porches opened: east two-floor and south porches now open bays on slender bamboo supports with decks/rails and shingled porch roofs, glazed bays behind; NE round porch and south semi-circular tower glazed on the curve; red-brick first floor band set back behind proud glazing, granite foundation, diamond/wave shingle bands and fan-motif lunettes, brick chimneys. SHARED-GERS GROUP flagged: same GERS/footprint/address as 72000022 Bell, Isaac, House — a shared-GERS group, not a duplicate to delete; modelled on 97001276 NHL evidence alone, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `b01926285757a70527c53cf94276dbd3d62ad76c38b3d4ff9eac20f3bee55e12`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.4, HELD)

Diamond/wave shingling modelled as pattern, not banding: paired-triangle diamond motifs on east/south upper walls and the north great gable, staggered wave/scallop shingle courses east and south. Dolphin entrance brackets modelled: curved stacked bodies with snout drops and tail flukes under a bracket cap, replacing the abstract block. South semi-circular tower glazing made legible: red-brick first floor, granite foundation, string courses, enlarged curved sash both storeys; NE round porch roof tied to the main block. Shared-GERS group with 72000022 flagged, modelled on 97001276 evidence alone.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `ea04c85839521ed291eb038ec43a1ca1656e06cb5a362b58e3d9b8526a17d985`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Judge reviews

# Judge review — 97001276 Bell, Isaac, Jr., House

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/97001276.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Point-in-footprint, polygon-overlap 1.00, named 'Isaac Bell House'. Same GERS/footprint/address as 72000022 Bell, Isaac, House: this is a shared-GERS group (NHL 97001276 + earlier listing), NOT a duplicate to delete; modelled on 97001276 nomination evidence alone, hence one-of-several with FP 4.0.

footprintProblem: one-of-several

Assessment: Pair of large east third-storey gables, sweeping shingled roofs, tall brick chimneys and red-brick first floor (some elevations) present. Wave/diamond shingle patterning only banded; dolphin entrance brackets absent; X-diagonals in proud glazing; panelization strong.

Largest discrepancy: Porches and round forms render as solid blank drums/walls: south semi-circular tower and NE round porch have no glazing, and east/south porches lack the slender bamboo supports and open bays of the c.1930/1973 photos.

Final scores: massing/roof 3.5, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.2)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Open the porches: slender supports, glazed/open bays, shingled porch roof flowing to main roof; glaze round tower/porch.
- Brick first floor on all documented elevations; diamond/wave shingle bands; fan-motif small-paned sash.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `b01926285757`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/97001276.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: East/south porches opened on slender bamboo supports with decks/rails/shingled roofs, NE round porch glazed on curve, red-brick first floor behind proud glazing, granite foundation and fan lunettes read. Shared-GERS group with 72000022 flagged, not a duplicate; modelled on 97001276 evidence alone.

Largest discrepancy: Diamond/wave shingling is only horizontal banding, dolphin entrance brackets are absent, and the south semi-circular tower remains largely blank; round porch reads detached in orthogonal views.

footprintProblem: one-of-several

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.4)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `ea04c8583952`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/97001276.png, compared against nomination Section 7
text and photos. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid clapboard texture kind, brick chimneys/first floor,
granite foundation, panelized walls/roofs, proud glazing — all verified.
Shared GERS footprint 3c6a3857 v3 with 72000022 (one-of-several) noted, not a
duplicate.

Assessment: True paired-triangle diamond shingle motifs now read on east/north
upper walls, east pair of third-storey gables, open bamboo-support porches,
glazed NE round porch and red-brick first floor match the photos in essence.
Wave shingling still reads as horizontal banding on south/west, dolphin
entrance brackets are modelled but illegible at facade scale, south tower
remains largely blank, and ground-floor glazing is oversized black slabs with
red-brown frames.

Largest discrepancy: Wave-pattern shingling still banding and dolphin brackets illegible at facade scale, with oversized dark ground-floor glazing.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.5/3.0/4.0 = 3.5

Verdict: PASS

Further iteration (stage-9): not worthwhile — pass bar met; remaining wave/bracket legibility polish is diminishing.
