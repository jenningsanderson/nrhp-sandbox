---
nrhp_ref: '79000276'
name: Ludlow Graded School
state: vermont
county: Windsor
city: Ludlow
address: High St.
gers_id: c7d8d63f-3a48-4db9-b625-d0e0229f121b
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Gabled entrance
  porch, regular tall sash, south-gable chimney and concrete-block ell now read, no regression; still
  held: assumptive L massing beside the Academy, sash render rust-brown, slate/asbestos roof distinction
  not legible, ell block bands are striped.'
lon: -72.69705551
lat: 43.39679795
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000276
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Gabled entrance
    porch, regular tall sash, south-gable chimney and concrete-block ell now read, no regression; still
    held: assumptive L massing beside the Academy, sash render rust-brown, slate/asbestos roof distinction
    not legible, ell block bands are striped.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: assumptive match (score 23.6); shared lot with Academy, flagged
sculpt: sculpt.py
anchor:
  lon: -72.69705551
  lat: 43.39679795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006ec9607b9c2c52c0f18e4248ccb2454014bd42d59e2c52c06ec493ddccb24540e4c2dc499f2c52c0e734b0fac8b24540bbed42739d2c52c0162f1686c8b245405cfc12969d2c52c070c2ce5ec7b2454081c75cbe9a2c52c071dc73aac6b245408d5e0d509a2c52c0ec055559cab24540c85c19549b2c52c01be61599cab245409377691e9b2c52c04ac09e65ccb24540ec2f606e9c2c52c0d9d6aab8ccb245406ec9607b9c2c52c0f18e4248ccb24540
  bbox:
  - -72.6972222
  - 43.3966878
  - -72.6969185
  - 43.396877
publishable: false
---

# 79000276 — Ludlow Graded School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.5/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Former graded school: 2.5-story wood-frame clapboard main block perpendicular street, three-bay gable front/four-bay west, similarly scaled ell rear east (Section 7).
- Intersecting gable roofs slate (asbestos west slope main), exterior brick chimney south gable peak.
- Two-stage square bell tower mansard roof removed 1940s, not modelled; small concrete-block ell southwest. Photos viewed.

## Match decision

weak-assumptive defensible: nearest footprint 16.4m, 356m2 L-plan main+ell; named Black River Academy footprint adjacent rejected (separate ref). Chosen c7d8d63f-3a48-4db9-b625-d0e0229f121b score 23.6, dist 16.4m,
area 356.4m2, Overture height 5.617122650146484, name None,
evidence ['dist 16.4m']. Anchor = footprint ring vertex-mean
(-72.69705551, 43.39679795), never the NRHP point [-72.69739836999997, 43.39688204000004].
Footprint problem: assumptive match (score 23.6); shared lot with Academy, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m; Overture height 5.6m under-read.
4. Judge gate (stage 3, HELD mean 2.5/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Entrance rebuilt as a gabled porch on four posts with rails and steps (not a bare slab on two posts), regular tall sash added to the three-bay gable front and four-bay west elevation, exterior brick chimney placed at the south gable peak (replacing the misplaced stack), small concrete-block ell built at the southwest with block-course bands, foundation band and corner boards; roof-material distinction noted in README (slate main, asbestos west slope).
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
