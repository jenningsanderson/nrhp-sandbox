---
nrhp_ref: '80002928'
name: Traill County Courthouse
state: north-dakota
county: Traill
city: Hillsboro
address: Off U.S. 81
gers_id: 18e3cfc1-ff67-4e1d-9c6c-6cc409231a27
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brown brick and
  pavilion columns added, but domed tower remains far too squat vs tall belvedere tower and pediment is
  a shard.
lon: -97.0637745
lat: 47.4036188
eave_height_m: 9.2
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002928
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brown brick and
    pavilion columns added, but domed tower remains far too squat vs tall belvedere tower and pediment
    is a shard.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0637745
  lat: 47.4036188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000b91d75cf154458c01690acb2a5b34740cb434bc3154458c04c8f0134a5b34740d80baab2144458c058f50368a5b34740558c4ef1134458c0b1266085a5b3474031b66b9d134458c0ff1fcc92a5b3474055302aa9134458c05ee04d12a6b3474097530262124458c05204824aa6b34740eadb93d1124458c0d8a7d205abb34740f686b13b134458c04d840d4fafb34740ea036e82144458c0c4a00216afb34740a23d038f144458c0775fdf98afb34740062b4eb5164458c0c4ce143aafb347404ef1b8a8164458c0121038b7aeb3474018d8bedb174458c071ea5e82aeb34740b9a40f02174458c0766ad37da5b34740b91d75cf154458c01690acb2a5b34740
  bbox:
  - -97.0639562
  - 47.4034791
  - -97.063622
  - 47.4037963
publishable: false
---

# 80002928 — Traill County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Buechner & Orth courthouse 1905: brown brick over white stone foundation, 2 stories over raised foundation, projecting central pavilion with paired columns/pilasters + dentiled pediment, modillion/dentil cornice, flat roof, tall domed tower with bull's-eye windows, belvedere + knob finial, stone Corinthian columns at tower angles, keystone-arch tower/centre-bay windows, linteled others, garlands/festoons. Photo viewed (rear from west).

Chosen GERS `18e3cfc1-ff67-4e1d-9c6c-6cc409231a27` v2, score 115.0, dist 0.0m,
area 697.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: named footprint, score 115.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.0637745, 47.4036188), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.2m, total 17.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): domed tower rebuilt tall with belvedere/finial and angle columns; central pavilion gets paired columns and a pediment; brown brick via wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
