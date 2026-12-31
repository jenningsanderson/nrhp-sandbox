---
nrhp_ref: '74000039'
name: Paine House
state: rhode-island
county: Kent
city: Coventry
address: Station St.
gers_id: 6ab68396-afe4-4517-8c17-0787649cae81
overture_version: 2
status: held
lon: -71.56441115
lat: 41.69133563333333
eave_height_m: 5.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000039.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000039.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000039
sculpt: sculpt.py
anchor:
  lon: -71.56441115
  lat: 41.69133563333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000929ca7951de451c0b55d57827bd84440eb5ad6581de451c02aca00ab7ed84440028063cf1ee451c0c5eaeae97ed844408572ecea1fe451c01931fd5c7ed844404826f10321e451c0a719f78b7ed84440d70eeb3221e451c043d0871d7cd84440929ca7951de451c0b55d57827bd84440
  bbox:
  - -71.5645263
  - 41.6912692
  - -71.5642912
  - 41.6913731
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
review_status: sculptor only, awaiting independent judge; no score claimed
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 40fd07a2-5597-47f6-ab40-8f8f173d5d28
  judge_agent: 1b6e5026-c6a8-4a8b-86ba-ce75e9c07049
  fix_agent: 0767fcac-23d0-4074-92d1-7b6c9f21064e
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000039 — Paine House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 2.5-storey shingled house on stone foundation, broad gable roof of steeper pitch on south; south entrance four-panel door, four-light transom, moulded frame; 6/6 sash plain wood-pegged frames; present chimney centrally located.
- Photo south+west: dark wood shingles, white trim, many irregular bays, small windows under low south eave, exposed basement with tavern entrance at ground level west, brick chimney near ridge.
- Original one-room SE corner, later enlarged; tavern use.

## Match decision

Chosen named 6ab68396 score 33.7 dist 25.2m area 175.7m2 name-sim 0.76 'Paine House Museum'. Rejected nearer unnamed c2a39c05 (29.0, 11.0m, 180.2m2) as neighbour: explicit reassignment by name convergence, score just under 34 but name+form (18.6x10.8m shingled saltbox-like plan) converge. Identity: strong by name, flagged reassigned.
Chosen GERS 6ab68396-afe4-4517-8c17-0787649cae81 (Overture version 2, score 33.7,
dist 25.2m, area 175.7m2). Anchor = footprint ring vertex-mean
(-71.56441115, 41.69133563333333), never the NRHP point (-71.56445451799993, 41.69159369500005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; South eave 5.4m north eave 6.8m ridge 9.6m from 2.5 storeys + steep south pitch/photo; Overture height 4.84m not total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.
5. Stage-5 fix (independent judge mean 3.30, FAIL): texture changed
clapboard -> shingle with shingle course bands on south/west; white trim
frames (lintels, sills, side strips) on south + west windows; small windows
added under the low south eave between bays; exposed-basement tavern
entrance modelled distinctly at the west end (stone basement face, full
door, trim surround); moulded entrance frame + four-light transom;
chimney cap reduced. Regression: steep-south saltbox massing and many-bay
rhythm unchanged, windows regular rectangles, under-eave windows offset
between bays without overlap. Candidate = rounds/stage-5.gltf, rebuilt
`uv run python sculpt.py` exit 0, render.png stage-5. Awaiting independent
re-judge; held/publishable unchanged.

## Judge reviews

# Independent judge — 74000039 Paine House

Final scores: massing 3.5, openings 3.5, features 3.0, materials 3.0, footprint 3.5, mean 3.30
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Steep-south saltbox massing and many-bay rhythm are present in code, but the model reads as a plain dark block: white trim of the photo is absent, texture is clapboard where nomination says shingled, small windows under the low south eave and the exposed-basement tavern entrance are not readable, and chimney cap is oversized.
footprintProblem: none

## Justification
Identity strong by name (Paine House Museum, reassigned over nearer unnamed neighbour, flagged). Regression/detail: stage-3 = candidate; south 6 windows + centre door and gable-end bays regular in code; no over-complication.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Use shingle texture/colour variation; add white trim frames; model small under-eave south windows and west basement tavern entrance distinctly; moulded entrance frame + four-light transom; reduce chimney cap.

## Re-judge (stage-5) — independent

Final scores: massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint 3.5, mean 3.40
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Shingle texture/bands, white trim, moulded entrance/transom fix stage-3 materials, but the added under-eave windows overlap the upper south window band (4.5-5.25 m vs 3.8-5.2 m) creating a cluttered double row not in the photo, west-end bays remain sparse vs the photo's many-bay west elevation, and the exposed-basement tavern entrance is not readable as such in render.
footprintProblem: none

Regression: candidate = rounds/stage-5.gltf (md5 match); steep-south saltbox massing and regular rectangular windows retained, but under-eave row is complexity added against the photo rhythm (regression noted above); chimney cap still oversized. Identity strong-by-name reassignment unchanged.
Judged independently from prior JUDGE/README/sculpt.py, cache-kent-3 nomination text/photos (sheet viewed), and judge-render-stage5.png rendered from candidate.gltf for this re-judge; candidate hash-checked against rounds/stage-5.gltf.
