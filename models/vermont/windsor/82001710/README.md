---
nrhp_ref: '82001710'
name: Fowler-Steele House
state: vermont
county: Windsor
city: Windsor
address: N. Main St.
gers_id: fe4cc75e-d25e-43a1-a39c-94f20f6c6552
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Eave-foot chimneys,
  relieving arches, fanlight entrance, clapboard rear gable and bracketed canopy now present, no regression;
  still held: merged main-plus-wing remains too long/low vs tall 5x4-bay house, eave chimneys are oversized
  towers and a cream band cuts the roof edge.'
lon: -72.3854006125
lat: 43.49006595
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001710
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Eave-foot chimneys,
    relieving arches, fanlight entrance, clapboard rear gable and bracketed canopy now present, no regression;
    still held: merged main-plus-wing remains too long/low vs tall 5x4-bay house, eave chimneys are oversized
    towers and a cream band cuts the roof edge.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: footprint merges main+wing; sub-blocks modelled
sculpt: sculpt.py
anchor:
  lon: -72.3854006125
  lat: 43.49006595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000febad39da71852c093196f2bbdbe45401846d50aae1852c0947bcbe6bbbe45400091d9b4ad1852c08ac51451b8be45403221e692aa1852c06c36a0efb8be4540261708a7aa1852c0d78a36c7b9be4540a9407793a91852c0a12fbdfdb9be454080d8d2a3a91852c03bdadda8babe4540e633ea6ba71852c08e626f18bbbe4540febad39da71852c093196f2bbdbe4540
  bbox:
  - -72.3856227
  - 43.4899999
  - -72.3852186
  - 43.490148
publishable: false
---

# 82001710 — Fowler-Steele House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.4/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Brick house: four-bay west gable Flemish bond, five-bay south eaves facade central entrance sidelights, seven-course American bond other elevations (Section 7).
- Brick walls two stories, wood-framed gables, rear gable clapboard; four chimneys asphalt roof, unusual eave-foot chimneys south/north.
- Recessed gable-roofed rear wing three bays, bracketed canopy entrance. Photos viewed.

## Match decision

confident (named, 0.3m, score 64.7). Chosen fe4cc75e-d25e-43a1-a39c-94f20f6c6552 score 64.7, dist 0.3m,
area 320.2m2, Overture height 4.732472896575928, name 'Fowler-Steele House',
evidence ['dist 0.3m', "name-sim 1.00 'Fowler-Steele House'"]. Anchor = footprint ring vertex-mean
(-72.3854006125, 43.49006595), never the NRHP point [-72.38555758099994, 43.490118625000036].
Footprint problem: footprint merges main+wing; sub-blocks modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.6m; Overture height 4.7m ML error ignored.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Tall house partitioned from the long merged wing (trim partition, steep cross-gable pavilion on the five-bay south front), floating chimneys replaced by eave-foot brick stacks on the south and north elevations, relieving arches over the south sash, fanlight-and-sidelight entrance, clapboard (trim) rear gable and bracketed canopy on the rear wing; window accent darkened so sash reads against brick.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
