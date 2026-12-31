---
nrhp_ref: '85003442'
name: Greenwood House
state: vermont
county: Windsor
city: Chester
address: VT 103
gers_id: 06671ec1-c8dd-4aa6-8422-8442c4ca004f
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Steep front gable,
  two-story bay, enlarged circular tower, two-story porch rails/spindle brackets/entrance pavilion and
  flared chimneys added, no regression; still held: house remains a 34m merged bar, porch is thin, sash
  render green, tower cap oversized.'
lon: -72.58666697931035
lat: 43.25784655862069
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003442
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Steep front gable,
    two-story bay, enlarged circular tower, two-story porch rails/spindle brackets/entrance pavilion and
    flared chimneys added, no regression; still held: house remains a 34m merged bar, porch is thin, sash
    render green, tower cap oversized.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2
footprint_problem: footprint merges house+porch+rear; sub-blocks + tower modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.58666697931035
  lat: 43.25784655862069
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000f9252c3b8e2552c078503f5efea045409494055d8c2552c0ae2182bbfda045402926ca398c2552c0e981ea7afda0454041518f238c2552c0c6072c6ffda045402fcf94e78b2552c067d1e05bfda04540ca6548ba8b2552c02b436678fda0454059db148f8b2552c02b9f8ac0fda045403c7d4e8b8b2552c02bfbae08fea045405ff70c978b2552c0c51b9947fea045408f4d976a8b2552c0c52f0620ffa045402fcf94e78b2552c0061f9441ffa045400c3ecdc98b2552c0a1c9b4ecffa0454000d8ca958b2552c0b939950c00a1454053a813758b2552c0dce1653c00a1454071efd0668b2552c000b8489000a1454053a813758b2552c03bd0f9df00a1454000efd3a78b2552c06b82a8fb00a14540b9fa56908b2552c0dc51f75c01a14540fa5c120c8c2552c06a3af18b01a14540e27904928b2552c06f6182bf04a14540a8aca6eb892552c0b66fa42204a14540e9cce26a892552c0201a27cf06a14540b3b04c648b2552c0cd01278007a14540fabbd28d8b2552c0bb82c87d06a1454029b000a68c2552c0325706d506a1454094a872358d2552c00a5a924d03a145403a747ade8d2552c07bfbce8a03a14540a5e2b5018e2552c016ac27a902a145406469f1738d2552c0583f918202a14540f9252c3b8e2552c078503f5efea04540
  bbox:
  - -72.5868061
  - 43.2577319
  - -72.5865123
  - 43.2580414
publishable: false
---

# 85003442 — Greenwood House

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

- Wood-frame clapboard gable-roof Greek Revival house superimposed Queen Anne features (Section 7).
- Elaborate two-story Queen Anne porch with circular corner tower southeast, two-story bay window emulating tower, gabled entrance pavilion spindlework pediment.
- Porch high slate hip roof, second story above entrance, turns east eaves one bay; front/rear chimneys flared caps. Photos viewed.

## Match decision

confident (point-in-footprint, score 90; current name Gingerbread Apartments). Chosen 06671ec1-c8dd-4aa6-8422-8442c4ca004f score 90.0, dist 0.0m,
area 364.3m2, Overture height 10.1, name 'Gingerbread Apartments',
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.58666697931035, 43.25784655862069), never the NRHP point [-72.58671374099998, 43.25791824400005].
Footprint problem: footprint merges house+porch+rear; sub-blocks + tower modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m, tower 13.8m; Overture height 10.1m.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: House partitioned from the 34 m merged bar (rear volume in light trim), steep front cross-gable and two-story bay built on the front facade, circular corner tower enlarged with tall sash and conical cap, two-story Queen Anne porch given rails, spindle brackets and a gabled entrance pavilion with pediment disc, flared-cap chimneys front and rear.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
