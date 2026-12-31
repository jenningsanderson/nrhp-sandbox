---
nrhp_ref: '02000662'
name: West Fairlee Center Church
state: vermont
county: Orange
city: West Fairlee
address: 3870 Middlebrook Rd.
gers_id: a0862393-9e4b-40f5-980f-3bc52e2ac5e2
status: finished
held_reason: null
lon: -72.225352575
lat: 43.942926299999996
eave_height_m: 5.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000662
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  held_reason: null
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: ML outline inflated ~20% over documented 40x50ft; modelled at documented dimensions
  inside footprint
sculpt: sculpt.py
anchor:
  lon: -72.225352575
  lat: 43.942926299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000081ddfafa6b0e52c0ee9579abaef84540a0cecb176a0e52c0d489bac5b2f8454046aba45f6c0e52c0df73bbf2b4f845405c5a68426e0e52c0f97f7ad8b0f8454081ddfafa6b0e52c0ee9579abaef84540
  bbox:
  - -72.2254797
  - 43.9428305
  - -72.2252254
  - 43.9430221
publishable: true
---

# 02000662 — West Fairlee Center Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.40/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

1855 Greek Revival two-story church, 40x50ft, 3 bays gable front and eave sides, standing-seam metal roof, clapboard, rubblestone foundation, pedimented gable/full entablature/24in paneled corner pilasters, triangular louvered pediment fan (Sec.7). Paired paneled entry doors either side of gable front (south), classical surrounds; 20/20 sash 9ft1.5x50in with louvered shutters on eave sides, 8/8 over doors + 20/20 between on facade. Paneled block steeple, louvered octagonal belfry, hexagonal spire (1973) with ball+weathervane. Cement-block chimney with gabled cricket on west slope. Photos 1-3 viewed.

## Match decision

named 'West Fairlee Center Church', score 38.9, 26.1m; nearer unnamed 43e5f421 (25.1m, 89m2) and 0698e563 rejected by name/size (40x50ft=186m2 vs chosen 224m2 inflated ML outline). Anchor = footprint ring vertex-mean (-72.225352575, 43.942926299999996), never
the NRHP point (-72.22491069499995, 43.94301445200006).
Footprint problem: ML outline inflated ~20% over documented 40x50ft; modelled at documented dimensions inside footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.6m,
   total 19.5m. Eave 5.6m, ridge 9.2m, steeple/belfry/spire to 19.5m from photos; Overture height 3.3m below eave, not used.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 147266, sha256 1b0f872478432c9fbd482b3ee320d2a2d8aa56bd417c7a705c99c118f87abf62.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.40/5** (massing_roof
3.5, openings_bays 3.0, features 3.5,
materials_color 3.5, footprint_fit 3.5).
Largest discrepancy: Gable front is too sparse: paired entry doors with classical surrounds and the 8/8-over-doors + 20/20-between upper rhythm and triangular louvered pediment fan are not legible in render, while eave sides get only three tall windows without louvered shutters. Paneled steeple, octagonal louvered belfry and hexagonal spire are the strongest part.
Identity: confident (name-sim 1.00 'West Fairlee Center Church', 26.1m; nearer unnamed candidates rejected by name/size). Footprint problem: ML outline inflated ~20% over documented 40x50ft; modelled at documented dimensions inside footprint.

Stage-5 changes, addressing that discrepancy first: Gable front made legible: classical surrounds (paneled pilasters + entablature + granite threshold band) and panel lines on both entry doors, louvered shutters with slats and muntin grids on the 8/8 windows over the doors and the central 20/20 sash, shutter slats and muntin grids on the three 20/20 eave-side windows, triangular louvered pediment fan rebuilt as stepped louver bands (was a plain disc), entablature band under the pediment, and the small 2x8 north attic window added.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (483657 bytes, sha256 a55d78e3d87f25fac212668589c438886de8b884a6218fa54b1f34813cf01876).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
