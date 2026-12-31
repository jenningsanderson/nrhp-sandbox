---
nrhp_ref: '75001302'
name: Towne-Williams House
state: north-dakota
county: Burleigh
city: Bismarck
address: 722 7th St., N.
gers_id: 6a75f33c-54cb-4404-b983-a3a87ff9d2eb
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Verandah opened
  with posts, but its roof still renders as broken shards and paired-window/bay rhythm is sparse.
lon: -100.781824
lat: 46.8125143
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001302
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Verandah opened
    with posts, but its roof still renders as broken shards and paired-window/bay rhythm is sparse.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.781824
  lat: 46.8125143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020d26f5f073259c036751e15ff67474020d26f5f073259c06a4e5e6402684740efcb99ed0a3259c03acac16c02684740efcb99ed0a3259c08f8cd5e6ff674740b3cd8de9093259c08f8cd5e6ff674740b3cd8de9093259c006f1811dff67474020d26f5f073259c036751e15ff674740
  bbox:
  - -100.781917
  - 46.812472
  - -100.7817
  - 46.812574
publishable: false
---

# 75001302 — Towne-Williams House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2-story frame clapboard house, fieldstone foundation, 3-bay front (east) with 3-sided 2-story bay + steepled tower right, roofed verandah across front + south wall with ornate posts/bracketed eaves, paired 2nd-story windows, medium hip shingled roof cross gables + front dormer, trellised balcony south. Photo viewed (front + north).

Chosen GERS `6a75f33c-54cb-4404-b983-a3a87ff9d2eb` v2, score 39.2, dist 0.8m,
area 173.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: score 39.2, dist 0.8m.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-100.781824, 46.8125143), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.6m, total 10.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): wraparound verandah opened (posts, floor, bracketed eaves instead of solid shard walls), bay dividers articulate the paired-window rhythm, south dormer added; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
