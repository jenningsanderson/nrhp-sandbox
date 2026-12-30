---
nrhp_ref: '76001356'
name: Stutsman County Courthouse and Sheriff's Residence/Jail
state: north-dakota
county: Stutsman
city: Jamestown
address: 504 3rd Ave., SE
gers_id: da286ce2-d1bd-46f2-83c9-da64ef82ea2f
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged 2840m2 complex
  footprint unchanged (modern east building excluded, anchor unverified); clock-tower/clock-arch and dormer
  silhouette still simplified vs the 1882 drawing.
lon: -98.70612003448275
lat: 46.90367381034483
eave_height_m: 10.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001356
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged 2840m2
    complex footprint unchanged (modern east building excluded, anchor unverified); clock-tower/clock-arch
    and dormer silhouette still simplified vs the 1882 drawing.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -98.70612003448275
  lat: 46.90367381034483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000baab0d0437ad58c01fdece19ac73474013af57fd36ad58c06ddd729aaa73474015bbc7e333ad58c0731074b4aa734740c2bc6ce033ad58c0a9b3a4eda9734740b6e33c5233ad58c09171d6f1a97347402d454d4f33ad58c0264b523ea9734740c9c7934932ad58c0f7c6b546a9734740f84b304132ad58c0f23dc857a77347409a94826e2fad58c0a4726e6ea77347401d177a692fad58c00a3e1757a6734740ca04b28d2ead58c0b13acd5da673474071ea5e822ead58c0834cd7b8a3734740bf000c152dad58c0a6c695c4a37347404ea4ea0d2dad58c03c8ca438a27347404b862d8727ad58c036b5c766a2734740c22c59ba27ad58c095acd4fdad73474095ee53fa2ead58c04e8a45c2ad734740064b75012fad58c0833bab60af734740bc0dc57828ad58c0b8205b96af73474050e4a48b28ad58c0c8c15bd6b3734740f8a7548932ad58c0ce6a2684b3734740874b338232ad58c01c3cb8e0b1734740d4b7cce932ad58c0c93d5dddb1734740167948e732ad58c01c846f50b173474074d76dab34ad58c03acb2c42b1734740381be1a334ad58c0b8205b96af734740b9a5d59038ad58c0a0b07a76af7347406d286b8a36ad58c0c5eef1f8ac7347404fcaa48636ad58c0079c001eac734740baab0d0437ad58c01fdece19ac734740
  bbox:
  - -98.7065775
  - 46.9033881
  - -98.7055376
  - 46.9039257
publishable: false
---

# 76001356 — Stutsman County Courthouse and Sheriff's Residence/Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Stutsman County Courthouse (1883) and Sheriff's Residence/Jail, 504 3rd Ave SE, Jamestown. Section 7 + Photos: eclectic 2-story Gothic Revival courthouse, ashlar granite foundation, brick/stone polychromy, east facade, north elevation, NE corner stair tower with clock-arch compositions, steep pediments, truncated pyramidal tower roof, dormer with bell-cast mansard on facade slope, transept gables bisecting hipped roof, tall paneled chimneys; 1926 2-story west addition; sheriff residence/jail 2-story red brick, hipped roof with dormers, 1-story front porch. Overture footprint is a merged complex (2840m2 incl. modern east county building, excluded); historic courthouse modelled in west/north portion, residence/jail south-west portion, both inside merged outline.

Chosen GERS `da286ce2-d1bd-46f2-83c9-da64ef82ea2f` v2, score 90.0, 0.0m from
NRHP point, 2840.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in merged complex footprint (score 90); modern east building excluded, historic blocks placed by facade/tower orientation.
Anchor = footprint ring vertex-mean (-98.70612003448275, 46.90367381034483), never the NRHP point.
Status: held — merged complex footprint (2840m2); principal historic courthouse + residence/jail modelled, modern east excluded, anchor unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 24.0m. Courthouse eave 10.5m, tower 24m from Photos (tower ~2.3x eave); Overture height 8.99m is complex mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): brick/stone polychromy made explicit (stone belt courses, granite foundation band, corner quoins), circular clocks added on three tower faces between stone bands, facade dormers and sheriff's-residence dormers/porch rail added. Merged complex footprint trap unchanged (modern east building excluded, anchor unverified); arched-opening rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
