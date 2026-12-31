---
nrhp_ref: '94001075'
name: Grace Episcopal Church
state: north-dakota
county: Pembina
city: Pembina
address: 152 Ramsey St. W.
gers_id: 4a317b2f-c00c-4d9f-b5f4-9e812a6b824c
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Merged 480m2 footprint
  unchanged (nave/tower in north strip, hall excluded, anchor unverified); spire/belfry still squat vs
  photo.
lon: -97.2461537625
lat: 48.965943525
eave_height_m: 5.4
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001075
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Merged 480m2 footprint
    unchanged (nave/tower in north strip, hall excluded, anchor unverified); spire/belfry still squat
    vs photo.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.2461537625
  lat: 48.965943525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000db55a3b2bc4f58c04dc34bcba37b484015095c0dbf4f58c0d5a01e91a57b4840b06e6182bf4f58c0ca26af84a47b48402b7e9de5c34f58c0aa0194d0a77b4840f5da6cacc44f58c064e53c08a67b484061c84510c24f58c023a0c211a47b48402b6a300dc34f58c066811bcea17b4840d419ceebbe4f58c03e0edeb29e7b4840db55a3b2bc4f58c04dc34bcba37b4840
  bbox:
  - -97.246379
  - 48.9657806
  - -97.2458922
  - 48.9660588
publishable: false
---

# 94001075 — Grace Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Grace Episcopal Church, 152 Ramsey St W, Pembina. Section 7 + Photos 1-3: one-story brick Gothic Revival, asymmetrical plan, bell-tower entrance with spire, steep gable nave, offset chancel, lancet stained windows, 1937 frame rear addition. Town grid rotated; u NE along nave, front NW. Overture footprint point-in but merged with hall/additions (480m2); church nave+tower modelled in north strip of uv outline, south hall excluded.

Chosen GERS `4a317b2f-c00c-4d9f-b5f4-9e812a6b824c` v2, score 90.0, 0.0m from
NRHP point, 480.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in merged footprint (score 90); principal church in north strip.
Anchor = footprint ring vertex-mean (-97.2461537625, 48.965943525), never the NRHP point.
Status: held — merged footprint (480m2); nave/tower modelled, hall/additions excluded, anchor unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.4m, total 15.0m. Nave eave 5.4m, ridge 9.6m, spire 15m from Photos; Overture height 4.75m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): bell tower strengthened with stone bands, lancets on three faces and a slimmer spire tier, nave buttresses/caps and lancet trim completed on both sides, foundation band added, and the 1937 frame rear addition modelled east of the chancel. Merged footprint trap unchanged (nave/tower in north strip, hall south excluded, anchor unverified); lancet rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
