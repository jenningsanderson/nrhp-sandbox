---
nrhp_ref: '100005263'
name: Viking Elementary School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 809 22nd Ave. South
gers_id: 7d248377-17c2-4108-8c08-45c0e47eaaa7
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Ribbon/entrance
  added; still generic one-story slab on assumptive footprint, placeholder nomination.
lon: -97.0379655727
lat: 47.8982066864
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005263
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Ribbon/entrance
    added; still generic one-story slab on assumptive footprint, placeholder nomination.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.0379655727
  lat: 47.8982066864
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000008dfb45bf6c4258c07b319413edf247404ef04dd3674258c01c295b24edf24740604436eb674258c009939856f9f24740eee478aa684258c04b541454f9f2474089c047b3684258c084d0e6ddfdf24740295316cf6a4258c049145ad6fdf247403a90f5d46a4258c0d666adb200f347409875b5cb6d4258c047acc5a700f34740f278ffc46d4258c043fbfd07fdf247400f3c6304794258c0f0ce90e0fcf247405702cef7784258c04c8e965ef6f24740b4d8dc87724258c0ffc23c75f6f2474066f6798c724258c0aad216d7f8f247406dbc85bf704258c051cfccddf8f24740619b9ec1704258c00979f30afaf247400abe69fa6c4258c056725f18faf24740f8808af46c4258c0bdb90908f7f2474087ae9f596d4258c0933a5c06f7f24740c86f1b576d4258c064181ccaf5f24740b0b783c76d4258c03b996ec8f5f247408638d6c56d4258c0dc20a4b8f4f2474004745fce6c4258c02f1fffbbf4f247408dfb45bf6c4258c07b319413edf24740
  bbox:
  - -97.0386363
  - 47.89786
  - -97.037587
  - 47.8984588
publishable: false
---

# 100005263 — Viking Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mid-Century Schools MPS: one-story brick flat-roof elementary school. Nomination PDFs placeholders - substitute evidence labelled.

Chosen GERS `7d248377-17c2-4108-8c08-45c0e47eaaa7` v2, area 2338.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: assumptive: 2338.8m2 footprint at 15.2m, only school-scale candidate. Status: held pending judge — assumptive nearest school-scale footprint 15.2m, score 24.8.
Anchor = footprint ring vertex-mean (-97.0379655727, 47.8982066864), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 5.1m. Principal footprint frame 0.58 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.5: "Generic one-story slab, no entrance/classroom identity; placeholder nomination." Stage-5 fix in `sculpt.py` `refine()`: S classroom ribbon with piers and projecting glazed entrance/canopy (repeated N; placeholder evidence unchanged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
