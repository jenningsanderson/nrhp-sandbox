---
nrhp_ref: '96000905'
name: Hoppin, Hamilton, House
state: rhode-island
county: Newport
city: Middletown
address: 120 Miantonomi Ave.
gers_id: 73df8126-9389-4ceb-89fd-6789f5524dc4
overture_version: 3
status: finished
lon: -71.2975474
lat: 41.5064685
eave_height_m: 10.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000905
sculpt: sculpt.py
anchor:
  lon: -71.2975474
  lat: 41.5064685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000024dcbf0d0cd351c051781a7ad5c044407c66a4390dd351c034a7261cd5c04440a0e3fe7e0cd351c00d82d8e3cfc04440720fae2509d351c018fc47f0d0c044406c94f59b09d351c0b715b13ed4c044404e9253e009d351c03f219628d6c0444066e88eb40ad351c0510251e6d5c0444024dcbf0d0cd351c051781a7ad5c04440
  bbox:
  - -71.2976822
  - 41.5063443
  - -71.2974333
  - 41.5065356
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
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 2ca3c1f4-3e7e-49b8-924b-ae13c17ced14
  rejudge_agent: 18a7d394-9e95-4c53-ad85-2aa8da897ba4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000905 — Hoppin, Hamilton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `e01c88e9b88e2fd15b0e1f48c81bb9e7184d0314ed65bf2e50428223be7ad2a7`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'substantial three-story wood framed transitional Italianate-Stick, Richard Upjohn 1856; 49x52ft, full basement, low hipped roof, three interior chimneys; main three-bay facade central entry overlaid by Italianate arcaded open porch with spooled railing raised 30in; two symmetrical one-story bow-fronted window bays flank main elevation capped by spool balustrades; rear one-story 19x34ft addition; heavy vertical chamfered timbering/corner posts, horizontal string courses at heads/sills/floors, clapboard panels floors 1-2, third floor diagonal cross timbering + board-and-batten, bracketed cornice deep overhang; ground floor two long 6/6 windows flank paired paneled doors, stained glass transom'. Photo detail confirms arcaded porch columns, spool/X balustrades, timbered panels.

## Match decision

Chosen named 'Hamilton Hoppin House' 73df8126 v3 score 46.9 name-sim 0.67, dist 9.7m, area 309.3m2; documented 49x52ft main (237m2) + 19x34ft rear addition (60m2) = c.297m2 convergence; outline is coarse/merged (8 pts), documented masses inset.
Chosen GERS 73df8126-9389-4ceb-89fd-6789f5524dc4 (Overture version 3).
Anchor = footprint ring vertex-mean (-71.29754737, 41.50646850), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Three storeys eave 10.6m, low hip ridge 13.4m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.4, HELD)

Bow-fronted bays glazed with curved sash (five lights per bow) and spool balustrade caps; third-floor diagonal cross-timbering on front and sides; paired panelled doors with stained-glass transom; finer porch spool/X railing; brick chimneys and brick basement.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `e0e227b3521cb818344138f68395b959ffd103a272dfb981bd17d1a0276cb7b1`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Judge reviews

# Judge review — 96000905 Hoppin, Hamilton, House

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/96000905.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Named 'Hamilton Hoppin House'; documented 49x52ft main + 19x34ft rear addition (c.297m2) converges with 309.3m2 footprint. Outline coarse (8 pts) with masses inset, but identity/dims sound; footprintProblem none. Note: nomination Photo 1 extract in cache is 0 bytes; judged on Photo 2 detail + Section 7 text.

footprintProblem: none

Assessment: Three-storey low-hipped mass, Italianate arcaded porch with balustrade, heavy timbering/string courses, three brick chimneys and rear addition present; closest to pass in tranche. Timber brown vs clapboard contrast plausible; X-diagonals in proud glazing; spool railing only suggested.

Largest discrepancy: Bow-fronted window bays flanking the main elevation render as solid blank drums with no windows, and third-floor diagonal cross-timbering/board-and-batten is absent.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.4)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Glaze the bow bays with curved sash and spool balustrade caps.
- Add third-floor cross-timbering; paired panelled doors/stained transom legibility; finer porch spool/X railing.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `e0e227b3521c`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/96000905.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Bow-fronted bays glazed with multiple lights and spool caps, third-floor diagonal cross-timbering reads front and sides, paired doors/stained transom and porch railing present against text/photo detail. No X-shard regression; timber X is documented.

Largest discrepancy: Bow bays read more as arched glazed bays than fully curved bow sash, and spool/filigree detail is simplified.

footprintProblem: none

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.5)

Verdict: **PASS** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)
