---
nrhp_ref: '78003079'
name: Soo Line Depot
state: north-dakota
county: McLean
city: Wilton
address: 1st St. and McLean Ave.
gers_id: eaddb6b6-494b-41af-9a8e-7739e636fe93
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Pagoda tower still
  reads as dark roof mass rather than square-to-octagonal flare with shallow conical roof vs photo; pentagonal
  agent window not legible in render.
lon: -100.78346930000001
lat: 47.159225625000005
eave_height_m: 3.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003079
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Pagoda tower still
    reads as dark roof mass rather than square-to-octagonal flare with shallow conical roof vs photo;
    pentagonal agent window not legible in render.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 4
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.78346930000001
  lat: 47.159225625000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000011493ec0243259c090b7014466944740fe8f5db3263259c0af8e2d1565944740b22c98f8233259c0a1b71dbf5c944740c5e57805223259c0ee201bed5d94474011493ec0243259c090b7014466944740
  bbox:
  - -100.7836121
  - 47.1590804
  - -100.7833265
  - 47.1593709
publishable: false
---

# 78003079 — Soo Line Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1.5-story frame depot 20x92ft, clapboard Soo Line maroon base/yellow upper, black shingle combination hip/gable roof, overhanging eaves on large brackets, gabled dormer SE end, broad low pagoda-like tower square-to-octagonal with shallow conical flared roof, pentagonal agent window, freight doors. Photo viewed.

Chosen GERS `eaddb6b6-494b-41af-9a8e-7739e636fe93` v1, score 31.4, dist 8.6m,
area 305.8m2, sources ['OpenStreetMap']. Identity: assumptive: nearest footprint 8.6m, score 31.4, long NW-SE outline fits 92ft depot+platform; held.
Status: held pending judge. Held: assumptive nearest <=25m; footprint includes platform/eaves, held.
Anchor = footprint ring vertex-mean (-100.78346930000001, 47.159225625000005), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.8m, total 9.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Pagoda tower rebuilt square-to-octagonal (octagonal upper stage, flared shallow 8-sided conical roof, finial), pentagonal agent window as a dark disc window on both long faces, larger eave brackets, and full-height freight doors at both ends. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
