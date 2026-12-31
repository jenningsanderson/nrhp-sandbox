---
nrhp_ref: '10000266'
name: Walla Theater
state: north-dakota
county: Pembina
city: Walhalla
address: 909 Central Ave
gers_id: 0a720eb2-ce2d-4ffc-b8e5-3ecead3408cb
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Truncated diamond
  footprint (256m2 vs 40x120ft nomination) unchanged and roof reads as a pitched slab, not the flat composition
  roof; blade sign is token.
lon: -97.9163297
lat: 48.92432483333334
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000266
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Truncated diamond
    footprint (256m2 vs 40x120ft nomination) unchanged and roof reads as a pitched slab, not the flat
    composition roof; blade sign is token.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.9163297
  lat: 48.92432483333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000070de4955a47a58c0eaae91c94e76484036ccd078a27a58c0ddcc8d8e5076484088372163a47a58c0b7d0950854764840159ee117a87a58c08fd3218150764840e64d8fb7a67a58c02052c2024e76484094f947dfa47a58c02bb28cc34f76484070de4955a47a58c0eaae91c94e764840
  bbox:
  - -97.9165096
  - 48.9242557
  - -97.9161665
  - 48.9244395
publishable: false
---

# 10000266 — Walla Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

Walla Theater (1948), 909 Central Ave, Walhalla. Section 7 (Photos PDF not digitized; exterior photos in Text): one-story rectangular 40x120ft facing SE onto Central Ave, Moderne, flat composition roof, decorative pale pink-beige cast-stone facade with turquoise bottom row, centred entrance with lighted marquee, ticket booth right with curved block glass, display windows either side, clay-tile side walls. Overture footprint point-in but truncated diamond (256m2 vs 40x120ft); modelled within footprint width/depth, facade SE (-v), u NE along Central Ave.

Chosen GERS `0a720eb2-ce2d-4ffc-b8e5-3ecead3408cb` v2, score 90.0, 0.0m from
NRHP point, 256.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in-footprint (score 90) but footprint truncated vs nomination 40x120ft.
Anchor = footprint ring vertex-mean (-97.9163297, 48.92432483333334), never the NRHP point.
Status: held — truncated footprint (256m2 vs 40x120ft nomination); modelled within Overture outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.2m, total 7.4m. Eave 6.2m one tall story, facade parapet 7.4m; Overture height 4.12m is a mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): marquee deepened with fascia lettering field and vertical blade sign (within total height), curved-glass ticket booth added right of entry, cast-stone piers and turquoise bottom row strengthened, and the blank rear/side clay-tile elevations opened with regular windows and a rear door. Truncated-footprint trap unchanged — model stays within the Overture outline, depth shortfall vs 40x120ft nomination remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
