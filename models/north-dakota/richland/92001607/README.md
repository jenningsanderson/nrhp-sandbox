---
nrhp_ref: '92001607'
name: St. Alban's Episcopal Church
state: north-dakota
county: Richland
city: Lidgerwood
address: Jct. of Hammond and Eastern Aves., SW corner
gers_id: 9e3b2c29-2393-4313-9e6c-99563eed4180
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Merged 606m2 church+hall
  footprint unchanged (west church portion only); tower cap reads flat/crenellated rather than the steep
  hipped wood-shingle roof in photos.
lon: -97.14560697857142
lat: 46.07525312142857
eave_height_m: 5.6
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001607
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Merged 606m2 church+hall
    footprint unchanged (west church portion only); tower cap reads flat/crenellated rather than the steep
    hipped wood-shingle roof in photos.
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
  lon: -97.14560697857142
  lat: 46.07525312142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000005ada04734f4958c054e81780a1094740fbbac2714f4958c0830a58bca20947401e1bdc31504958c0ad8905bea2094740f59b2e30504958c0be929a2ca4094740facb9310514958c07cd11e2fa40947409bac510f514958c03a24100aa50947402298593a554958c0341f2114a50947401c936a44554958c09eee3cf19c0947406cfd3e2d504958c07a747ee59c094740b9dfa128504958c031b610e4a00947404c906c09544958c096f14aeda0094740ed702a08544958c0b9ad88f5a1094740e2b7d738514958c012b1d2eea1094740ad174339514958c03ca64984a10947405ada04734f4958c054e81780a1094740
  bbox:
  - -97.1458293
  - 46.0751006
  - -97.1454739
  - 46.0753503
publishable: false
---

# 92001607 — St. Alban's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

St. Alban's Episcopal Church, Hammond & Eastern, Lidgerwood. Section 7 + Photos 1-3: one-story fieldstone Late Gothic Revival, steep gable nave, side porch west end of south side, prominent entry tower with steep hipped wood-shingle roof/crenellations, wood-shingle gable ends, pointed-arch windows with stone voussoirs, stepped buttresses, rose window back of nave. Overture footprint merged with hall (606m2) south of offset NRHP point; church modelled west portion, hall east excluded.

Chosen GERS `9e3b2c29-2393-4313-9e6c-99563eed4180` v2, score 18.1, 21.9m from
NRHP point, 606.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 21.9m merged footprint; church west portion.
Anchor = footprint ring vertex-mean (-97.14560697857142, 46.07525312142857), never the NRHP point.
Status: held — assumptive nearest <=25m (21.9m) + merged footprint; west church modelled, hall excluded.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.6m, total 12.5m. Nave eave 5.6m, ridge 9.8m, tower 12.5m from Photos; Overture height complex mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): entry-tower crenellations completed on all four faces over a stone band, stepped buttress caps and stone voussoir bands over nave lancets, enlarged rose window, foundation band and side-porch door added. Merged church+hall footprint trap unchanged (west church portion modelled, hall excluded); pointed-arch rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
