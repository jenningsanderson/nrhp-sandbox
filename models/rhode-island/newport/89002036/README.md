---
nrhp_ref: '89002036'
name: Witherbee School
state: rhode-island
county: Newport
city: Middletown
address: Green End Ave.
gers_id: 7e260e2e-6f31-4cdc-85de-2beef554c813
overture_version: 2
status: finished
lon: -71.2889182
lat: 41.5064346
eave_height_m: 4.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002036
sculpt: sculpt.py
anchor:
  lon: -71.2889182
  lat: 41.5064346
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000073c7516f7cd251c02ac35d62d1c044403d3b2a487dd251c09fe74f1bd5c044409b5434d67ed251c0edcc4e50d4c04440d1e05bfd7dd251c078a85c97d0c0444073c7516f7cd251c02ac35d62d1c04440
  bbox:
  - -71.2889915
  - 41.5063657
  - -71.2888449
  - 41.5065035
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
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 2ca3c1f4-3e7e-49b8-924b-ae13c17ced14
  rejudge_agent: 18a7d394-9e95-4c53-ad85-2aa8da897ba4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002036 — Witherbee School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `ab57634ac6b797593889ecb9125f6722495563c4a93ce4b5c74e678800e9dc4d`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: '1-1/2-story, small (25 x 42'), gable-roofed schoolhouse... 3 by 3 bays... decoratively cut cedar shingles... deep basement of mortared rubblestone... ridge runs north and south; southern gable-end forms entrance front. Standing forward are a 1-story projecting bay and a tower, with connecting portico. Projection topped by pediment mirroring end gable. Tower two stories, intended to hold a bell... classroom walls west, north, east each two windows... bands of plain cedar shingles alternate with roundcut... attic gable ends half round windows.' Photo 1 south front: tower left with steep pyramid roof and louvered openings, pedimented projecting bay right, portico centre, patterned shingles, chimney behind.

## Match decision

Chosen named 'Witherbee School' 7e260e2e v2 score 54.0 name-sim 1.00, dist 11.0m, area 109.5m2, plan 8.5x13.3m matching documented 25x42ft (7.6x12.8m) plus tower/bay. Nearer unnamed e82840d1 36.6/3.4m area 159.7m2 rejected: too large/merged and unnamed vs name-exact size-convergent footprint.
Chosen GERS 7e260e2e-6f31-4cdc-85de-2beef554c813 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.28891820, 41.50643460), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; 1.5 storeys eave 4.9m, ridge 8.6m, bell tower pyramid to 10.4m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.3, HELD)

Paired louvered tower bell openings on front and sides, projecting-bay pediment mirroring the end gable with lunette, arched entrance transom treatment, shingle banding toned to alternating plain/round-cut cedar (not white stripes), brick chimney, stone-grey rubblestone basement.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `bfc4678189b1efad64d05fc7d30bc8cbc2fb18a4f80a9a8d402bec3e839b458a`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Judge reviews

# Judge review — 89002036 Witherbee School

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/89002036.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Named 'Witherbee School' footprint chosen over nearer unnamed merged candidate; plan 8.5x13.3m converges with documented 25x42ft (7.6x12.8m) plus tower/bay. Identity and size are the strongest in this tranche.

footprintProblem: none

Assessment: Tower with steep pyramid roof, projecting bay, connecting portico and half-round attic window present; side classroom windows two per wall as documented. Patterned cedar shingle bands render as over-strong white stripes; chimney white not brick; rubblestone basement near-black. Glazing proud/dark/regular.

Largest discrepancy: Tower signature incomplete: louvered bell openings absent on the tower front (blank tower), and the projecting bay's pediment mirroring the end gable is missing, against Photo 1.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.3)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Add paired louvered tower openings and bay pediment; arched entrance treatment as photo.
- Tone shingle banding to alternating plain/round-cut cedar, not white stripes; brick chimney; stone-grey basement.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `bfc4678189b1`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/89002036.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Paired louvered tower bell openings now read front and sides, projecting-bay pediment mirrors end gable with lunette, arched entrance transom, brick chimney and rubblestone basement match Photo 1/text. No regression.

Largest discrepancy: Shingle banding still reads as regular horizontal stripes rather than decoratively cut cedar, and fine portico detail is simplified.

footprintProblem: none

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 4.0 (mean 3.5)

Verdict: **PASS** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)
