---
nrhp_ref: '74000040'
name: Waterman Tavern
state: rhode-island
county: Kent
city: Coventry
address: Maple Valley Rd.
gers_id: db09c3b2-a171-46d9-b2a5-7c37eeb0eee2
overture_version: 1
status: held
lon: -71.659649025
lat: 41.7194804
eave_height_m: 6.2
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000040
sculpt: sculpt.py
anchor:
  lon: -71.659649025
  lat: 41.7194804
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9e1ba1839ea51c01776622019dc4440540bdb0539ea51c0713d659016dc44407f09264836ea51c0d7a6b1bd16dc4440de3f715b36ea51c07cdfae4d19dc4440e9e1ba1839ea51c01776622019dc4440
  bbox:
  - -71.6597349
  - 41.7194386
  - -71.6595631
  - 41.7195222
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
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000040 — Waterman Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 2.5-storey five-bay mid-18th-c. farmhouse, fieldstone foundation, gable roof, centre brick chimney; narrow clapboards front/south, wider rear, shingles on gable ends.
- Main cornice projects as individual moulded cornices over five second-storey facade windows; side windows splayed lintels all three stories; rear windows extremely narrow; central doorway five-light transom, eight-panel door; NE one-storey gabled ell and west garage (not in matched footprint, not modelled).
- Photo from SW: white clapboard south front, dark shingled west gable, black shutters, white-painted chimney, door hood.

## Match decision

Chosen db09c3b2 score 59.0 dist 6.0m area 119.3m2 name-sim 1.00 'Waterman Tavern' (>=34), rect 14.0x8.8m = main block only. Identity: certain.
Chosen GERS db09c3b2-a171-46d9-b2a5-7c37eeb0eee2 (Overture version 1, score 59.0,
dist 6.0m, area 119.3m2). Anchor = footprint ring vertex-mean
(-71.659649025, 41.7194804), never the NRHP point (-71.65980725899993, 41.719504510000036).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m ridge 9.3m from 2.5 storeys/photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.

## Judge reviews

# Independent judge — 74000040 Waterman Tavern

Final scores: massing 4.0, openings 3.5, features 3.5, materials 3.5, footprint 4.0, mean 3.70
Verdict: PASS (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Five-bay south front, centre chimney, individual window cornices and door hood are in code, but shutters merge with glazing in render making windows read oversized/paired, the dark shingled west gable is only a thin overlay (east gable reads white), and the NE ell/west garage outside the footprint are absent.
footprintProblem: none

## Justification
Identity certain: named match, footprint is main block only. Regression/detail: stage-3 = candidate; bay rhythm regular 5-bay, rear narrow windows coded; no silhouette-detail error (chimney, not spire).
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Separate shutters visually from sash (narrower, offset, distinct tone); make west gable end genuinely dark shingle in geometry/material; reduce chimney cap; note ell/garage omission in README (already flagged) or model if footprint allows.
