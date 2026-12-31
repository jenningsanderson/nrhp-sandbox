---
nrhp_ref: '83000167'
name: Gardiner, Capt. Oliver, House
state: rhode-island
county: Kent
city: Warwick
address: 4451 Post Rd.
gers_id: 0f62d40e-d5ab-4aad-8596-eba2331ffe88
overture_version: 2
status: finished
lon: -71.4487548
lat: 41.6697254
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000167
sculpt: sculpt.py
anchor:
  lon: -71.4487548
  lat: 41.6697254
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c54d57c1b9dc51c0de6d837fb6d544401f57d92db8dc51c0a3f9ade7b5d5444061a8c30ab7dc51c011df2ea0bcd54440079f419eb8dc51c04c530438bdd54440c54d57c1b9dc51c0de6d837fb6d54440
  bbox:
  - -71.4488376
  - 41.6696138
  - -71.448672
  - 41.669837
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: bdab2d94-38d9-4f62-887f-80dd0d493d46
  judge_agent: d5fbd23d-7d12-4889-9d9d-e1f3816f759c
  fix_agent: b2bbecf1-516b-44dd-af04-f8d7928de7fe
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 83000167 — Gardiner, Capt. Oliver, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- ca.1750, 2.5-story gambrel-roofed timber-framed clapboard Colonial, irregular six-bay east facade, central doorway with transom/Federal interlace frieze behind early-20th-c. entrance portico (east), open porch south, 1.5-story gambrel ell north, two brick end chimneys (20th-c. exterior south, original interior north, massive), 12/12 windows. Photo ph-1 street/east facade facing NW: long gambrel slope, portico centre, south exterior chimney left, north chimney with date plaque right, ell beyond.

## Match decision

Chosen 0f62d40e score 90.0 point-in-footprint dist 0.0m area 191.0m2, 23.4x8.2m NNE rectangle converging with east facade + north ell in one merged outline; margin over 489fdbe3 (18.4, 21.6m, 76.9m2 NW neighbour). Identity confident; footprint merged main+ell.
Chosen GERS 0f62d40e-d5ab-4aad-8596-eba2331ffe88 (Overture version 2, score 90.0,
dist 0.0m, area 191.0m2). Anchor = footprint ring vertex-mean
(-71.44875480, 41.66972540), never the NRHP point (-71.44875415999996, 41.66971280300004).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/gambrel ridge 9.2m from 2.5 stories + photo gambrel proportion; Overture h6.17 is ML roof under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. No Mapillary
used (NPS photos sufficient).

## Stage 5 (judge fix, 2026-12-30)

Addressing JUDGE.md HELD 3.10: east facade re-spaced to irregular six bays
(5 windows + central door, both floors); north ell shrunk/lowered
(v -3.4..3.4, eave 3.9, ridge 6.5) so main gambrel dominates; south porch
moved to south end wall; 4-column portico; brick-red chimneys, whiter
clapboard with wall baseColorFactor now written (texture_from_stage/
wall_color_from_stage=5) so render is white not beige; stone foundation.
Regression check vs stage-3 render: windows regular, gambrel/chimney
silhouettes unchanged in type, no added irregular ornament. Saved
`rounds/stage-5.gltf` (= candidate), rendered `render.png`, verified
`uv run python sculpt.py` exit 0. Not implemented: Federal interlace/
transom detail beyond frieze band; porch/portico still project beyond
merged footprint (documented features). Awaiting independent re-judge;
no new score claimed.

## Judge reviews

# Judge review — 83000167 Gardiner, Capt. Oliver, House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + photos in cache-kent-5, README/sculpt.py, and
`judge-render.png` rendered from `candidate.gltf` (= rounds/stage-3)
with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Final scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: East facade has five bays (4 windows + door), not the documented irregular six, and the 1.5-story north ell is modelled almost as a second main block
footprintProblem: partial

## Per-category justification
- Massing/roof 3.5: Gambrel main (eave 5.6, ridge 9.2) + lower gambrel ell and end chimneys match Sec.7/photo; ell u2.5..11.7/eave4.8/ridge7.8 is too long/tall vs small ell glimpsed beyond north chimney, making merged footprint read as twin blocks.
- Openings/bays 3: Regular sash both floors, central door; but only 4 east windows + door =5 bays, not irregular six-bay; ell/rear rhythm sparse/inferred.
- Features 3: Portico, south porch, frieze band, two chimneys present; portico only 2 columns with pyramidal cap, south porch placed on east face at south end not south elevation, no transom/interlace detail.
- Materials/color 3: Clapboard texture, muted roof; walls render beige not white clapboard, chimneys near-black accent not brick.
- Footprint fit 3: Point-in-footprint, 23.4m length fits merged main+ell; portico/porch project to v-6.9 beyond footprint, ell width/height overfills merged outline.

## Identity assessment
Confident identity (score90, point-in, NNE rectangle); footprint merged main+ell, not wrong building.

## Regression/detail check
Windows regular, no overlap regression; gambrel silhouette correct (not gable), chimneys not spires; complexity low on portico/porch.

## Concrete fix instructions
1. Add sixth irregular east bay, re-space around central door per photo.
2. Shrink/lower north ell (eave/ridge, width) so main dominates; move south porch to south end wall.
3. Brick-red chimneys, whiter walls, 4-column portico with proper gable/hip cap.

Retry verification (2026-12-30): prior JUDGE.md found complete (not partial); independent re-check of README/sculpt.py, cache-kent-5 photo ph-1, and regenerated `judge-render.png` from current `candidate.gltf` confirms scores/verdict above unchanged.

## Re-judge (stage-5, 2026-12-30, independent)

Re-judged stage-5 `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
against prior JUDGE/README/sculpt.py, cache-kent-5 nomination text/photos, and
regenerated `judge-render.png` via `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: South exterior chimney still reads as an oversized full-height red slab and the south porch is a flat slab; ell remains long, though now subordinate
footprintProblem: partial

Per-category: Massing/roof 4: gambrel main now clearly dominates lowered gambrel ell (eave3.9/ridge6.5). Openings/bays 3.5: irregular six-bay east facade in code/render, ell/rear rhythm still sparse/inferred. Features 3.5: 4-column portico, south-end porch, frieze band; no transom/interlace detail, porch roof flat. Materials/color 3.5: white clapboard and brick chimneys now render; foundation is dark band, not stone. Footprint fit 3: confident merged main+ell footprint, portico/porch project beyond it.
Regression check: Windows regular, gambrel (not gable) and chimney (not spire) silhouettes preserved; no over-complication regression vs stage-3.
