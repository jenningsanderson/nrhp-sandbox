---
nrhp_ref: '75001305'
name: Gingras House and Trading Post
state: north-dakota
county: Pembina
city: Walhalla
address: NE of Walhalla off ND 32
gers_id: 3b754a40-2e29-470f-a09b-c7548ef962d1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Trading-post building
  still excluded (house principal only, assumptive identity); cedar roof courses render as over-regular
  stripes and rear addition is blank.
lon: -97.89130975
lat: 48.93678
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001305
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Trading-post building
    still excluded (house principal only, assumptive identity); cedar roof courses render as over-regular
    stripes and rear addition is blank.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.89130975
  lat: 48.93678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000096b4e21b0a7958c076c24b70ea7748407633a31f0d7958c0bfd6a546e877484006da1d520c7958c08ac91b60e67748400d198f52097958c042b5c189e877484096b4e21b0a7958c076c24b70ea774840
  bbox:
  - -97.891426
  - 48.936718
  - -97.891194
  - 48.936842
publishable: false
---

# 75001305 — Gingras House and Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Gingras House and Trading Post, NE of Walhalla off ND 32. Section 7 + Photos 1-3: both 1.5 stories, square-hewn oak logs dovetailed, high-pitched roof originally cedar shingles, house double-hung windows, slant sash at verges, boxed cornices, rear addition. Two similar footprints (house + trading post); nearest modelled as house principal, trading post excluded. Front south-east (-v), u NE along ridge.

Chosen GERS `3b754a40-2e29-470f-a09b-c7548ef962d1` v4, score 25.4, 14.6m from
NRHP point, 112.7m2, sources ['Microsoft ML Buildings']. Identity: assumptive nearest 14.6m (score 25.4); two log buildings, house principal chosen.
Anchor = footprint ring vertex-mean (-97.89130975, 48.93678), never the NRHP point.
Status: held — assumptive nearest <=25m (14.6m); trading-post footprint excluded, identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.6m, total 7.6m. Eave 3.6m 1.5-story log house, ridge 7.6m from Photos 1-3.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): log construction made legible: alternating horizontal log-course bands on all elevations, enlarged dovetailed corner blocks, boxed cornice, slant-sash gable windows and cedar-shingle roof courses. Trading-post building remains excluded (separate footprint, assumptive identity trap unchanged); regular double-hung rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
