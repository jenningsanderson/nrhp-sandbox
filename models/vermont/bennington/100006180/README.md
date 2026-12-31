---
nrhp_ref: '100006180'
name: Norton, Julius and Sophia, House
state: vermont
county: Bennington
city: Bennington
address: 300 Pleasant St.
gers_id: b2915b47-994d-4b79-bfaa-7c42f263bae8
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; VT nomination text
  only (photo log, no building photos in PDF): monumental tetrastyle portico with thickened columns/pediment/podium,
  side porches, dormers and fenestrated cross-gabled rear section now read. Remaining: front facade behind
  portico is blank with no legible French/entablature windows, side porches are small slabs, dormers are
  tiny roof spikes, and main roof reads hip/gable mix rather than temple-front gable.'
lon: -73.192826325
lat: 42.879409824999996
eave_height_m: 8.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006180
  substitute: 'Vermont SHPO nomination PDF (NPS pdfhost not digitized): https://outside.vermont.gov/agency/ACCD/ACCD_Web_Docs/_Drupal%207%20ACCD%20Website%20Document%20Library/documents/Historic%20Preservation/Bennington_300%20Pleasant%20Street%20form.pdf'
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; VT nomination
    text only (photo log, no building photos in PDF): monumental tetrastyle portico with thickened columns/pediment/podium,
    side porches, dormers and fenestrated cross-gabled rear section now read. Remaining: front facade
    behind portico is blank with no legible French/entablature windows, side porches are small slabs,
    dormers are tiny roof spikes, and main roof reads hip/gable mix rather than temple-front gable.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint merges main block, side porches and rear section
sculpt: sculpt.py
anchor:
  lon: -73.192826325
  lat: 42.879409824999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fd4575df564c52c0e24856348c704540fd4575df564c52c0aa6ba3f08f7045408da7d4db554c52c07be706f98f704540756506e0554c52c05c9a1194917045400fb16609574c52c05c9a1194917045400fb16609574c52c01943ef43947045403810374c594c52c01943ef43947045404f520548594c52c0e24856348c704540fd4575df564c52c0e24856348c704540
  bbox:
  - -73.1929503
  - 42.8792787
  - -73.1927404
  - 42.8795247
publishable: false
---

# 100006180 — Norton, Julius and Sophia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 2099ca38c265670c12ac854778b9ed92), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1846 Greek Revival temple-front main block, 2.5-story 3x4-bay sidehall plan, flushboard, front-gable roof, monumental pedimented tetrastyle Doric portico (VT nomination Sec.7; NPS pdfhost not digitized).
- Matching smaller Doric side porches, floor-length French windows, entablature windows, gabled dormers, corner brick chimneys; c.1880 Queen Anne cross-gabled rear section.

## Match decision

matched score 39.0, nearest 1.0m, 300 Pleasant St. Footprint problem: footprint merges main block, side porches and rear section.
Anchor = footprint ring vertex-mean (-73.192826325, 42.879409824999996), never the NRHP point.
Eave 8.6m, total 11.8m; Overture height 8.2.

Materials gap/substitute: Vermont SHPO nomination PDF (NPS pdfhost not digitized): https://outside.vermont.gov/agency/ACCD/ACCD_Web_Docs/_Drupal%207%20ACCD%20Website%20Document%20Library/documents/Historic%20Preservation/Bennington_300%20Pleasant%20Street%20form.pdf

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: VT nomination text only (photo log, no photos in PDF): monumental pedimented tetrastyle Doric portico renders as a two-story thin-slab balcony on stick columns, matching side porches/French windows/entablature windows are absent or slits, gabled dormers are tiny, and Queen Anne cross-gabled rear section is a blank box.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Thin-slab balcony removed; portico rebuilt as a monumental pedimented tetrastyle Doric portico — four thickened columns, deep entablature, pediment with tympanum disc, podium and wide steps. Matching smaller Doric side porches with hipped roofs, columns, rails and floor-length French windows added on both side elevations; entablature-window row and larger gabled dormers on both roof slopes; Queen Anne rear section given a cross-gable and regular two-row fenestration instead of a blank box.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 2099ca38c265670c12ac854778b9ed92). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
