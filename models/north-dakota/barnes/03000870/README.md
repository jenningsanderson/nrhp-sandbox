---
nrhp_ref: 03000870
name: Midland Continental Railroad Depot
state: north-dakota
county: Barnes
city: Wimbledon
address: 401 Railway St.
gers_id: 9c851dab-cca3-4a99-af15-66fe398d02a8
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Wimbledon sign boards
  are lettering fields only and barely legible; freight doors dominate the end elevations vs the photo's
  paired-window rhythm.
lon: -98.45911057500001
lat: 47.168618975
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000870
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Wimbledon sign
    boards are lettering fields only and barely legible; freight doors dominate the end elevations vs
    the photo's paired-window rhythm.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.45911057500001
  lat: 47.168618975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a2222eb5f9d58c01f0027ca94954740aaee3614639d58c0416e75ef97954740689d4c37649d58c0d77b3bd395954740f230a30e619d58c0204e16ad929547406a2222eb5f9d58c01f0027ca94954740
  bbox:
  - -98.4592417
  - 47.1685387
  - -98.4589794
  - 47.1686992
publishable: false
---

# 03000870 — Midland Continental Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Midland Continental Railroad Depot, 401 Railway St, Wimbledon. Section 7 + Photos 1-3: 24x54ft two-story wood-frame combination freight/passenger depot, hip roof with deep soffit, drop siding, single-story bay window south elevation, brick chimney at ridge centre, paired 2/2 windows, sliding freight doors, Wimbledon signs. NRHP point-in footprint (12.9x24.3m parallelogram) rejected by size; Overture-named Midland Continental Depot Transportation Museum footprint 221m away is 17.9x7.4m = 54x24ft exact, chosen. u NW along long axis, front SW (+v).

Chosen GERS `9c851dab-cca3-4a99-af15-66fe398d02a8` v1, score 15.4, 221.5m from
NRHP point, 160.9m2, sources ['OpenStreetMap']. Identity: reassignment: point-in rejected by size; named museum footprint dims exact 54x24ft.
Anchor = footprint ring vertex-mean (-98.45911057500001, 47.168618975), never the NRHP point.
Status: held — reassignment 221m from NRHP point; named footprint dims exact, identity assumptive.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 9.2m. Eave 6.8m two stories, hip ridge 9.2m from Photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): single-story bay window glazed on three faces with trim cap, sliding freight doors with rails/stiles added at both ends, large Wimbledon sign boards (lettering field only) centred on both long elevations, and the long elevations filled to the documented paired-window rhythm. Hip roof, chimney and regular bays kept; 221m reassignment trap unchanged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
