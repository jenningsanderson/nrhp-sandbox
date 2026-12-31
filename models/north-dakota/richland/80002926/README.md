---
nrhp_ref: '80002926'
name: Richland County Courthouse
state: north-dakota
county: Richland
city: Wahpeton
address: Off ND 13
gers_id: db121935-38f7-4c25-8322-1577daa88bf0
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Octagonal tower/dome
  still squat vs the photo's tall tower; crenellated parapet now over-regular and basement band over-dark.
lon: -96.60618308
lat: 46.265460843999996
eave_height_m: 12.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002926
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Octagonal tower/dome
    still squat vs the photo's tall tower; crenellated parapet now over-regular and basement band over-dark.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.60618308
  lat: 46.265460843999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a00000088a5dcd8c72658c01407d0effb214740cfc76b14c82658c0a9c6a6f0fb214740a648be12c82658c01f95acd4fd214740c3894391c92658c0ddd330d7fd214740ceaa2a8fc92658c0d07b63080022474051f9d7f2ca2658c08fbae70a002247407a7885f4ca2658c09c9ceb45fe214740321f10e8cc2658c0845a1d4afe214740fc7e7be8cc2658c084d0e6ddfd214740ba275998cf2658c0960dc6e3fd214740ae06729acf2658c08b7fe9fefb2147403c0675dbcf2658c0203fc0fffb214740668522ddcf2658c04491a45afa2147405a643bdfcf2658c069e388b5f82147400105cd9dcf2658c0d423b2b4f82147402b847a9fcf2658c0d5cdc5dff62147406ddb9cefcc2658c0c390e6d9f6214740029b73f0cc2658c05898744af6214740f7370df6cb2658c02f19c748f6214740b63412fcca2658c0059a1947f6214740ebd4a6fbca2658c070928bd6f621474017a5df19c82658c05e55acd0f6214740ed253218c82658c05dab98a5f8214740dba337dcc72658c05dab98a5f8214740b2248adac72658c03959b44afa21474088a5dcd8c72658c01407d0effb214740
  bbox:
  - -96.6064375
  - 46.2653283
  - -96.6059477
  - 46.2656263
publishable: false
---

# 80002926 — Richland County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Richland County Courthouse (1912), 418 2nd Ave N, Wahpeton. Section 7 + Photos 1-3: Bedford limestone over rusticated Kettle River sandstone basement, paired fluted Corinthian columns supporting entablature/pediment on south front facade, tall octagonal limestone tower with windows on eight sides, metal dome with bull's-eye windows, belvedere/ball finial, stone cornices/crenelated parapets, three-pane rectangular windows. NRHP GIS point offset ~225m north among houses (rejected by size); chosen Overture footprint at courthouse address, 39x34m, height 10.5m.

Chosen GERS `db121935-38f7-4c25-8322-1577daa88bf0` v2, score 0.0, 222.5m from
NRHP point, 940.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassignment: NRHP point offset ~225m, house candidates rejected; footprint at 418 2nd Ave N converges size/height.
Anchor = footprint ring vertex-mean (-96.60618308, 46.265460843999996), never the NRHP point.
Status: held — reassignment: NRHP point offset ~225m; chosen footprint at nomination address, identity assumptive.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.5m, total 24.0m. Eave/parapet 12.5m, dome top 24m from Photos; Overture height 10.55m corroborates eave.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): octagonal tower raised/slimmed with stone rings, cardinal tower windows and bull's-eye dome windows, belvedere/ball finial within total height; paired Corinthian columns (four pairs with capitals/bases) carrying an enlarged entablature and pediment; flat slab replaced by a low hip roof and crenelated parapets completed on all sides; rusticated basement band added. Regular three-pane rhythm kept; NRHP-point reassignment trap unchanged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
