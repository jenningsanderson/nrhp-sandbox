---
nrhp_ref: '88003073'
name: Army and Navy YMCA
state: rhode-island
county: Newport
city: Newport
address: 50 Washington Sq.
gers_id: 1a64933c-bace-406e-acb3-be6c31af1456
overture_version: 1
status: held
lon: -71.31348
lat: 41.4905537
eave_height_m: 17.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003073
sculpt: sculpt.py
anchor:
  lon: -71.31348
  lat: 41.4905537
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000882b67ef0cd451c09e06b1d8cbbe4440d474875e10d451c0506caa93d8be44405c38b5d812d451c080aec78ed7be4440cd2445bf11d451c0706072a3c8be44402da3474211d451c064703903c8be44407af8d79711d451c0f977c773c7be444021de848c11d451c0530b804cc6be4440ce10d8e610d451c04ef2237ec5be4440e655421c10d451c0bf654e97c5be4440697c15cf0fd451c06b4d4e48c6be444004fcbf8f0fd451c08938e7f1c5be44405f95b0db0cd451c0f7f58df9cabe4440edabbc2e0dd451c0d305065acbbe4440882b67ef0cd451c09e06b1d8cbbe4440
  bbox:
  - -71.3136503
  - 41.490402
  - -71.3132848
  - 41.4909844
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 424ecbc2-2500-4ae1-bfcf-8cd974b2c76e
  rejudge_agent: fc541eaf-813d-47d2-b1e5-748e25a15d34
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003073 — Army and Navy YMCA

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `7b55817965762c4fc63cc5af54b96b4a5260dc4b89355e74f2f81535e6b9cbe2`), verified standalone rerun exit 0
(completion run 2026-12-31; original sculptor's render timed out before
README was written, sculpt/stages unchanged).
Facade-facing `render.png` rendered and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'five-story, flat-roofed, Beaux-Arts... pale buff masonry and brick... polychrome terra-cotta'; 'four intersecting masses form a right-angled triangle with truncated point at Washington Square': five-bay entrance facade south, Meeting St west polygonal bay, central five-story block, 'four-story, low-pitch gable-roof gymnasium' at back, one-story Farewell St section with roof terrace. Main block: 'light grey ashlar granite basement... first floor pale buff polished limestone... second, third, fourth floors pale buff glazed brick with quoined end bays... frieze of blue, yellow, white, green terra-cotta panels envelopes fifth floor... recessed-paneled roof parapet sheathed in copper'; entrance 'central round-arch, flanked by similar round-arch windows'; gym 'three high round-arch windows... row of five double-hung below... diamond pattern frieze... cylindrical heating stack'. Photo 1 confirms five-storey buff facade, arched ground floor, terra-cotta frieze band.

## Match decision

Chosen 1a64933c v1 score 90.0 point-in-footprint, area 1170.8m2, triangular 30.7x64.4m block; merged check: footprint is the whole irregular block (front+central+gymnasium+1-storey infill), larger than the c.9,500sqft lot in text, flagged too-big-merged; four documented masses inset within it.
Chosen GERS 1a64933c-bace-406e-acb3-be6c31af1456 (Overture version 1).
Anchor = footprint ring vertex-mean (-71.31347995, 41.49055368), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; five storeys eave
   17.5m, parapet 19.0m; gymnasium four storeys to gable 15.5m; Overture
   height 12.1m rejected as mean/merged.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 2.6, HELD)

Five-bay entrance facade restored: central round-arch entrance flanked by round-arch windows and outer arch bays, all proud of the pale limestone first floor over grey granite basement (bands set back so they no longer hide openings); polychrome terra-cotta frieze as blue/yellow/white/green panels between and above fifth-floor openings; copper parapet instead of black band; quoined end bays as alternating limestone blocks; four documented masses kept inset within the merged whole-block footprint (too-big flag kept).
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `6ac55b36e86fd80a1fce5455217fbff0361da032c2301ca9d7a53e13f88e72fc`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.0, HELD)

Side/rear masses fenestrated: east elevations of front and central masses and rear central/gymnasium elevations given regular upper-floor sash and ground-floor round arches, infill granite basement, so no long blank tan slabs remain. Polychrome frieze rebuilt as an enveloping terra-cotta band: continuous terra-white ground around both five-storey masses on all elevations with blue/yellow/white/green panels between and above fifth-floor openings (glazing proud of the band), diamond motifs on the gymnasium frieze. Too-big merged footprint flag kept.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `3e01656ea2f51fd53f9750ee818d62407819f5b6cd253603ec27923eeabdbacc`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Judge reviews

# Judge review — 88003073 Army and Navy YMCA

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/88003073.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Point-in-footprint but footprint is the merged whole irregular block (1170.8m2, 30.7x64.4m), larger than the documented lot; four documented masses inset within it. Normalized footprintProblem: too-big (README too-big-merged).

footprintProblem: too-big

Assessment: Long central block, gymnasium with three high round-arch windows and cylindrical stack, and one-storey section are present in massing. Quoined end bays absent; upper windows too tall/paired vs photo's narrow single sash with wide piers. Buff masonry plausible; panelization visible; glazing proud/dark but bay rhythm wrong on front.

Largest discrepancy: Entrance facade fails against Photo 1: ground floor is a blank cream wall with the central round-arch entrance and flanking round-arch windows missing/hidden, and the polychrome terra-cotta fifth-floor frieze renders as a solid near-black band with no panels or fifth-floor windows.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5 (mean 2.6)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Restore five-bay entrance facade: central + flanking round arches, limestone first floor over granite basement, quoined end bays.
- Terra-cotta frieze as blue/yellow/white/green panels with fifth-floor openings; copper parapet, not black band.
- Correct upper window size/rhythm to photo; verify inset masses against merged footprint edges.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `6ac55b36e86f`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/88003073.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Five-bay entrance restored: central round-arch entrance flanked by round-arch windows/outer arches proud of pale limestone over granite basement, quoined end bays and copper parapet read against Photo 1. Four masses inset, too-big flag retained.

Largest discrepancy: Whole-block too-big-merged footprint leaves long blank tan side/rear masses; polychrome frieze is sparse coloured blocks between fifth-floor windows rather than an enveloping terra-cotta band.

footprintProblem: too-big

Re-judge scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 2.5 (mean 3.0)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `3e01656ea2f5`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/88003073.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid brick texture kind, granite/limestone/copper tones,
panelized long walls, proud glazing, documented masses inset not inflated in
the merged footprint — verified.

Assessment: Side/rear fenestration and the enveloping terra-cotta frieze band
are verified on all elevations; five-bay arched entrance front remains the
strong elevation. Frieze panels are oversized flat primary-colour blocks, the
west rear lower mass is still a long blank tan slab, gymnasium shows one high
arch and two lower sash against the documented three-over-five, and the
Meeting Street polygonal bay does not read.

Largest discrepancy: Merged whole-block too-big footprint caps footprint fit, compounded by cartoon-scale frieze panels and a still-blank rear lower mass.

footprintProblem: too-big

Re-judge scores: 3.0/3.5/3.0/3.0/2.5 = 3.0

Verdict: HELD

Further iteration (stage-9): not worthwhile for the verdict — footprint-capped (too-big merged block); model polish alone cannot reach the pass bar.
