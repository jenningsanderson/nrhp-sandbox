---
nrhp_ref: '85001245'
name: Lawrence, Amos, House
state: vermont
county: Bennington
city: Manchester
address: Richville Rd.
gers_id: 4db4ee97-a7e6-4474-8048-9b200ffab44f
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; 1.5-story rear shed
  ell, ridge-end chimneys, fretwork-pilaster sidelighted entrance and returning eaves entablature fix
  the stage-3 missing-ell/entrance discrepancy with no regression to the 5-bay Greek Revival block; still
  held because the ell lies beyond the main-block-only 82m2 footprint, ell/front openings are sparse plain
  rectangles, fretwork is plain pilasters, and wall panelization diagonals show in the render.
lon: -73.05241875
lat: 43.1652662
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001245
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; 1.5-story rear
    shed ell, ridge-end chimneys, fretwork-pilaster sidelighted entrance and returning eaves entablature
    fix the stage-3 missing-ell/entrance discrepancy with no regression to the 5-bay Greek Revival block;
    still held because the ell lies beyond the main-block-only 82m2 footprint, ell/front openings are
    sparse plain rectangles, fretwork is plain pilasters, and wall panelization diagonals show in the
    render.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: footprint (82m2) appears to cover main block only/understates house+ell; Overture height
  4.9m disagrees with 2.5-story form
sculpt: sculpt.py
anchor:
  lon: -73.05241875
  lat: 43.1652662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0bff7ed5a4352c02283818c259545407f32c687594352c0987f9994279545407eb960ba5a4352c0389f3a5629954540bf4692205c4352c0c2a2224e27954540c0bff7ed5a4352c02283818c25954540
  bbox:
  - -73.052498
  - 43.1652084
  - -73.0523395
  - 43.165324
publishable: false
---

# 85001245 — Lawrence, Amos, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 ec32ef0541e75773dd5753889c510ff5), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1840 early Greek Revival farmhouse, 2.5-story wood-frame clapboard, Georgian plan, 5-bay eaves-front east facade, slate gable roof, marble-slab foundation (Sec.7).
- Sidelighted central entrance with fretwork paneled pilasters/entablature, full eaves entablature returning on gable ends, 2/2 sash, interior chimney each ridge end; 1.5-story rear shed ell.

## Match decision

matched score 52.9, 5.5m, exact name 'Amos Lawrence House'. Footprint problem: footprint (82m2) appears to cover main block only/understates house+ell; Overture height 4.9m disagrees with 2.5-story form.
Anchor = footprint ring vertex-mean (-73.05241875, 43.1652662), never the NRHP point.
Eave 6.4m, total 9.0m; Overture height 4.911486625671387.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.5). Largest discrepancy: The 1.5-story rear shed ell is missing entirely (footprint covers main block only, 82m2); chimneys are not at the ridge ends and the fretwork-pilaster sidelighted entrance and returning eaves entablature are absent.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Missing 1.5-story rear shed ell added behind the main block (walls, shed roof, windows; it lies beyond the main-block-only footprint and is flagged as such), chimneys moved to the two ridge ends, fretwork-pilaster entrance with entablature and sidelights added, and the eaves entablature returned across both gable ends.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 ec32ef0541e75773dd5753889c510ff5). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
