---
nrhp_ref: '75001301'
name: Former North Dakota Executive Mansion
state: north-dakota
county: Burleigh
city: Bismarck
address: 320 Ave. B, E.
gers_id: 8ff69dc6-c208-4a0b-b26f-0d0577faa91b
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Two-storey porch
  and cross gables now read, but sash rhythm remains sparse/X-shard and Victorian trim/bay detail is missing.
lon: -100.7864525
lat: 46.8108985
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001301
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Two-storey porch
    and cross gables now read, but sash rhythm remains sparse/X-shard and Victorian trim/bay detail is
    missing.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -100.7864525
  lat: 46.8108985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002db308c5563259c06daaee91cd6747402db308c5563259c0b1355b79c967474094fab2b4533259c0b1355b79c967474094fab2b4533259c06daaee91cd6747402db308c5563259c06daaee91cd674740
  bbox:
  - -100.786546
  - 46.810836
  - -100.786359
  - 46.810961
publishable: false
---

# 75001301 — Former North Dakota Executive Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story mid-Victorian house, spacious attic top floor, single-story rear utility wing, large 2-story front porch (1919, south) substantially altering front, widow's walk removed, chimneys, carriage house excluded. Photo viewed (front south + west). Named footprint dist 11.7m score 28.3, name convergence.

Chosen GERS `8ff69dc6-c208-4a0b-b26f-0d0577faa91b` v2, score 28.3, dist 11.7m,
area 198.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: named footprint (Former Governors' Mansion), score 28.3; identity by name.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-100.7864525, 46.8108985), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.4m, total 10.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): two-storey front porch opened up (posts, balcony slab/rail) and two cross gables with arched attic windows break the plain hip roof; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
