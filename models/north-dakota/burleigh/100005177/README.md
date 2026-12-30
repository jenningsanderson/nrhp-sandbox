---
nrhp_ref: '100005177'
name: Our Lady of the Annunciation Chapel at Annunciation Priory
state: north-dakota
county: Burleigh
city: Bismarck
address: 7500 University Dr.
gers_id: 87692453-6406-4c95-82ca-c0bdf468ef40
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Merged priory portion/reassigned
  location unchanged; zigzag shell is a flat striped slab and banner cross void is a grey shard.
lon: -100.7540221
lat: 46.7217109
eave_height_m: 8.5
total_height_m: 30.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005177
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Merged priory
    portion/reassigned location unchanged; zigzag shell is a flat striped slab and banner cross void is
    a grey shard.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -100.7540221
  lat: 46.7217109
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005d2beb483f3059c03b48991e5e5c47404ab72572413059c0b2c3f3ad6a5c474018833ddc443059c0a67796c5695c4740cab447b9453059c0f414de8a695c47408542041c423059c0db786638545c47401094dbf63d3059c0692d16d0555c47405d2beb483f3059c03b48991e5e5c4740
  bbox:
  - -100.7542556
  - 46.7213202
  - -100.753782
  - 46.7220056
publishable: false
---

# 100005177 — Our Lady of the Annunciation Chapel at Annunciation Priory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Marcel Breuer chapel 1963, NOT digitized at NPS (placeholder PNG); substitute SAH Archipedia/Annunciation Monastery: split granite fieldstone walls leaning inward, hyperbolic-paraboloid/zigzag concrete shell roof, dalle-glass transept light, 100ft concrete bell banner south with cross void + 3 bells, chapel runs north from banner, seats ~500. GIS point ~700m east of true coords 46.72167,-100.75389; OSM footprint there is merged priory complex, chapel portion modelled.

Chosen GERS `87692453-6406-4c95-82ca-c0bdf468ef40` v1, score 0.0, dist 705.0m,
area 1482.7m2, sources ['OpenStreetMap']. Identity: reassigned to true coords + merged complex footprint portion; not digitized; held.
Status: held pending judge. Held: NPS not digitized (substitute sources), reassigned + merged priory footprint portion; identity held.
Anchor = footprint ring vertex-mean (-100.7540221, 46.7217109), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.5m, total 30.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): bell-banner cross void rendered as a dark recess (not a blue patch), zigzag shell folds, dalle-glass transept windows and three bells added; merged/reassigned footprint trap unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
