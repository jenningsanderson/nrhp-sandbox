---
nrhp_ref: 86000753
name: Grover School
state: utah
county: wayne
city: Grover
address: Off UT 117
gers_id: fb9b8c4d-f46c-497a-8dc8-a378f529f2ca
overture_version: 3
status: held
lon: -111.35166471111111
lat: 38.229643588888884
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000753
anchor:
  lon: -111.35166471111111
  lat: 38.229643588888884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a0d7e95182d65bc0d2dad9fc641d434004e275fd82d65bc0149c55fa641d4340b1e31afa82d65bc0aaa91bde621d43408fd1f01c80d65bc0396403e9621d4340e2cf4b2080d65bc0bac61d25651d4340a6272cf180d65bc067c8c221651d43406566b0f380d65bc0252f21d5661d43402876d95482d65bc013f241cf661d4340a0d7e95182d65bc0d2dad9fc641d4340
  bbox:
  - -111.351745
  - 38.2295797
  - -111.3515694
  - 38.2297007
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 86000753 — Grover School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Grover School (1935 WPA), off UT-117 / W 100 North, Grover. Section 7 + Photos pp.1,3 viewed. One-story tightly fitted sawed-log building stuccoed outside/plastered inside, low-pitched hip roof, rectangular single classroom, hip-roof entrance portico symmetrically on principal (south) facade between bands of windows, architrave molding, paneled double doors, tall stovepipe/chimney in photo, fenced yard.

## Match decision

Identity-held: nearest candidate 29.9m score 10.1, 156m2 15.4x13.4m with north protrusion, size convergence single-classroom school; smaller east candidates 87d55a0c 57m2 / 79018c97 89m2 rejected as house-scale despite published town coordinate east. Portico modelled south per nomination (trace protrusion north noted as possible rear trace). Anchor unverified.
Anchor = footprint ring vertex-mean (-111.35166471111111, 38.229643588888884), never the NRHP
point [-111.35137205999996, 38.229833246000055]. Footprint 155.9 m2, dist 29.9 m,
score 10.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.4 m. Eave 3.6/hip top 5.4m photo; Overture 3.03m approx. eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Full trace modelled: main block plus centred north protrusion (no 5.5 m discarded); portico entablature/architrave added (documented portico still projects south of trace wall, flagged), architrave window heads, tall slender stovepipes replacing brick chimney, side/rear windows tied to classroom/protrusion. Regression/detail: south paired window bands + centred double doors retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 86000753 Grover School (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint-fit: 2/5

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: 5.5 m of the chosen footprint's depth is simply discarded (walls stop at V1-5.5) while the portico is pushed outside the trace to the south — the model neither fills nor explains its footprint, and the trace's north protrusion is unaccounted for.
footprintProblem: unsure-match

## Critique

- Low hip roof and one-story classroom massing are plausible, but the block is long/flat and the hip reads as a shallow lid with excessive overhang.
- South facade rhythm (paired window bands flanking centred double doors under hip portico) matches the photo well; side/rear windows are invented regularity.
- Portico is two bare columns and a floating hip cap with no architrave/entablature; tall stovepipe(s) in photo became a single brick chimney block. Stucco colour is acceptable but featureless; sawed-log construction is invisible.

## Fix instructions (next round)

- Resolve the match: either model the full trace including the north protrusion with evidence, or re-match to a footprint the building actually fills; do not truncate 5.5 m silently. Keep portico within the verified plan.
- Add portico entablature/architrave molding and paneled double doors, replace brick chimney with tall stovepipe(s) as photographed, and justify side/rear window counts.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Modelling the full trace turned the documented rectangular single-classroom school into an L-shaped two-volume building with a large north hip-roofed protrusion that neither Section 7 nor the photos show; the match itself remains unverified.
footprintProblem: unsure-match

- South facade (paired window bands, centred double doors, portico with entablature/columns, tall stovepipes, stucco colour) matches the photo reasonably, but the portico roof is a flat shed slab, not the documented hip portico, and it still projects south of the trace wall.
- Side/rear windows on the protrusion are invented regularity; sawed-log construction remains invisible under featureless stucco.

Regression check: Stage-3 to stage-5: regression in massing — stage-3 truncated the trace but read as the photographed rectangular school; stage-5 fills the trace by inventing a second volume. Portico/stovepipe detail improved and south window rhythm did not regress.
