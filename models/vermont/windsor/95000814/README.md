---
nrhp_ref: '95000814'
name: Progressive Market
state: vermont
county: Windsor
city: Hartford
address: 63 S. Main St.
gers_id: f8b2231e-122c-44e2-8aef-373d0173a051
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Rockface block
  storefront with course bands, glazing, awning, sign band, distinguished frame house/block ell/shed and
  offset chimney now read, no regression; still held: block texture is flat striped bands, awning stripes
  not legible, assumptive reassigned footprint.'
lon: -72.31888321818182
lat: 43.64643011818182
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000814.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000814.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000814
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Rockface block
    storefront with course bands, glazing, awning, sign band, distinguished frame house/block ell/shed
    and offset chimney now read, no regression; still held: block texture is flat striped bands, awning
    stripes not legible, assumptive reassigned footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2
footprint_problem: assumptive-flagged reassignment (score 30.8, 9.2m); concrete-block front modelled flat
  sub-block, flagged
sculpt: sculpt.py
anchor:
  lon: -72.31888321818182
  lat: 43.64643011818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000083a44fab681452c0daed0e84bfd245407033260e6a1452c09e037058bfd2454076210cf2691452c03a72497abdd245407dcad69f691452c0346d5a84bdd2454083cfc595691452c070438cd7bcd2454041b22550691452c040bfefdfbcd245408f94884b691452c0db27918ebcd24540c0aecb95661452c0287d21e4bcd24540251818c3661452c0df7c34e6bfd245408af4914a671452c0d34444d6bfd2454096157948671452c015d8adafbfd2454083a44fab681452c0daed0e84bfd24540
  bbox:
  - -72.3189731
  - 43.6463793
  - -72.3187613
  - 43.6464813
publishable: false
---

# 95000814 — Progressive Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.1/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Progressive Market: original frame two-story gable-end house, front removed 1922 for two-story rockface concrete-block structure (Section 7).
- 1922 one-story rockface block ell north, shed addition rear, asbestos shingle frame roof, flat tarpaper block roof.
- Brick chimney offset between block addition and house; entry sidelights beaded board. Photos viewed.

## Match decision

weak reassigned: f8b2231e (153m2) house+block; top 874m2 footprint merges neighbours, rejected. Chosen f8b2231e-122c-44e2-8aef-373d0173a051 score 30.8, dist 9.2m,
area 153.4m2, Overture height 7.2, name None,
evidence ['dist 9.2m']. Anchor = footprint ring vertex-mean
(-72.31888321818182, 43.64643011818182), never the NRHP point [-72.31865565899994, 43.64635904900007].
Footprint problem: assumptive-flagged reassignment (score 30.8, 9.2m); concrete-block front modelled flat sub-block, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.2m; Overture height 7.2m.
4. Judge gate (stage 3, HELD mean 2.1/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Rockface concrete-block storefront made the front identity: block panel with horizontal block-course bands, large storefront glazing, striped awning, plain sign band and upper sash reinstated; frame house re-materialled in light trim against the block front, one-story block ell and rear shed distinguished, offset brick chimney and sidelighted entry added.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
