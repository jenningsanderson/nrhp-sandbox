---
nrhp_ref: '93001175'
name: Spaulding, Zachariah, Farm
state: vermont
county: Windsor
city: Ludlow
address: Town Hwy. 38 S of Ludlow town center
gers_id: 53724071-d900-4ad2-b399-1656033b5360
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Georgian block
  partitioned from ell, invented west porch removed, south centre entrance and repeated gable windows
  added, no regression; still held: one green roof still spans farmhouse and ell so the 1.5-story ell
  never separates in massing, sash rust-brown, assumptive footprint.'
lon: -72.69149254999999
lat: 43.3811194
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001175
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Georgian block
    partitioned from ell, invented west porch removed, south centre entrance and repeated gable windows
    added, no regression; still held: one green roof still spans farmhouse and ell so the 1.5-story ell
    never separates in massing, sash rust-brown, assumptive footprint.'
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
footprint_problem: assumptive-flagged reassignment; ell merged in rectangle, flagged
sculpt: sculpt.py
anchor:
  lon: -72.69149254999999
  lat: 43.3811194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d269824d422c52c09801c2e2cbb045402596ef74422c52c048911040c5b04540eb6c6d86402c52c06cddbc27c5b045409840005f402c52c0bb4d6ecacbb04540d269824d422c52c09801c2e2cbb04540
  bbox:
  - -72.6915562
  - 43.3810167
  - -72.6914289
  - 43.3812221
publishable: false
---

# 93001175 — Spaulding, Zachariah, Farm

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

- 1798 Georgian plan farmhouse clapboard, rectangular three-by-five-bay 2.5-story, stone/concrete foundation, green asphalt roof, ell north (Section 7).
- West gable facing road repeated windows south wall; 1.5-story ell six-over-nine gable window.
- c.1840 early barn + c.1870 addition, milkhouse, shed separate, not modelled. Photos viewed.

## Match decision

reassigned within polygon: 53724071 (215m2, 22.4x9.6m rect) farmhouse+ell; top 49.9m2 candidate is milkhouse, h9 candidates are barns, rejected. Chosen 53724071-d900-4ad2-b399-1656033b5360 score 30.0, dist 44.0m,
area 215.2m2, Overture height None, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.69149254999999, 43.3811194), never the NRHP point [-72.69097753210832, 43.38143911227019].
Footprint problem: assumptive-flagged reassignment; ell merged in rectangle, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.4m; no Overture height.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Georgian farmhouse partitioned from the merged rectangle (west 3x5-bay block with its own roof, east 1.5-story ell lowered in light trim with its own gable roof and sash), invented west-gable porch removed, centre entrance with surround built on the south wall, repeated west-gable windows and the ell's six-over-nine gable window added, foundation band and corner boards.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
