---
nrhp_ref: '92000964'
name: Squire, Frederick, House
state: vermont
county: Bennington
city: Bennington
address: 185 North St.
gers_id: 4ceed2ca-57b8-4ef8-81c9-a5d13d848e12
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Cross-gable with
  half-timbered/stucco panel, two-story projecting bays, cut-shingle courses, wraparound porch return,
  tall chimney and paler clapboard address the stage-3 single-box discrepancy; still held because identity
  remains an assumptive reassignment, cut-shingle bands render as heavy black stripes, cross-gable/bays
  read as blank or garbled masses, and Queen Anne surface ornament remains applied blocks rather than
  readable half-timbering/shinglework.
lon: -73.1966913
lat: 42.8825487
eave_height_m: 7.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000964
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Cross-gable with
    half-timbered/stucco panel, two-story projecting bays, cut-shingle courses, wraparound porch return,
    tall chimney and paler clapboard address the stage-3 single-box discrepancy; still held because identity
    remains an assumptive reassignment, cut-shingle bands render as heavy black stripes, cross-gable/bays
    read as blank or garbled masses, and Queen Anne surface ornament remains applied blocks rather than
    readable half-timbering/shinglework.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
footprint_problem: top candidate (20.5x8.4m, h6.0) rejected as too low/thin for 2.5-story house; second
  candidate (16.2x12.8m, h10.1) reassigned by size/height at North/Gage corner
sculpt: sculpt.py
anchor:
  lon: -73.1966913
  lat: 42.8825487
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e2aa5736984c52c017c38b74f57045404fc9def7944c52c017c38b74f57045404fc9def7944c52c080dd9f41f9704540e2aa5736984c52c080dd9f41f9704540e2aa5736984c52c017c38b74f5704540
  bbox:
  - -73.1967903
  - 42.8824907
  - -73.1965923
  - 42.8826067
publishable: false
---

# 92000964 — Squire, Frederick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 a755eb0f9ff6a1cabe2dff11d2d58ec9), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1887 Queen Anne house, large 2.5-story, irregular form, rich clapboard/decoratively cut shingle surfaces, two-story projecting bays (Sec.8; Sec.7 continuation not in PDF).
- Only known Bennington house of period with half-timbering/stucco ornament; front and rear porches added c.1910; photo shows cross-gable, wraparound porch, bay windows, tall brick chimney.

## Match decision

assumptive reassignment flagged; supplied weak score 33.3 was for rejected candidate. Footprint problem: top candidate (20.5x8.4m, h6.0) rejected as too low/thin for 2.5-story house; second candidate (16.2x12.8m, h10.1) reassigned by size/height at North/Gage corner.
Anchor = footprint ring vertex-mean (-73.1966913, 42.8825487), never the NRHP point.
Eave 7.8m, total 11.6m; Overture height 10.1.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5,
openings_bays 2.5, features 2.5, materials_color 2.5,
footprint_fit 2.5). Largest discrepancy: Irregular Queen Anne form is a single gabled box with porch: cross-gable, two-story projecting bays, half-timbering/stucco ornament and cut-shingle surfaces are absent; identity is an assumptive reassignment after rejecting the top candidate, and wall colour is unverified brown.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Irregular Queen Anne form built up from the single gabled box: cross-gable through the main roof with half-timbered/stucco gable panel (uprights + rails), two-story projecting bays with hipped caps and windows on both sides, cut-shingle courses banding the upper storey, wraparound porch return, tall brick chimney, and the unverified brown wall lightened to a pale clapboard tone. Identity remains the flagged assumptive reassignment.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 a755eb0f9ff6a1cabe2dff11d2d58ec9). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
