---
nrhp_ref: '100011895'
name: First Presbyterian Church
state: north-dakota
county: Cass
city: Fargo
address: 620 Second Avenue North
gers_id: 968b74aa-51cd-4c11-8d5e-449a42ace3dc
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stone/merlons/belfry
  slats improved; corner tower still plain block, windows sparse, footprint includes west addition, NPS
  not digitized.
lon: -96.79083259333333
lat: 46.87783318
eave_height_m: 11.0
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011895
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stone/merlons/belfry
    slats improved; corner tower still plain block, windows sparse, footprint includes west addition,
    NPS not digitized.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -96.79083259333333
  lat: 46.87783318
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000f0b215ea9f3258c00bbec4b35f7047401f65c405a03258c0c916ee015f704740603711a2a13258c0ed1ae3795f70474072153026a23258c0664348275c70474065d707a3a33258c08f4c2c955c704740e13a6b5ca43258c0eb611ee8577047403b6986f9973258c0fff2244454704740cbcae5f5963258c0cc56a87f5a704740dca8047a973258c0b442eca75a70474012f0106b963258c08d0c721761704740c99063eb993258c03f83972a62704740a58636009b3258c0fb4ad6975b70474086f425659c3258c08f94e3045c7047407b4908fb9b3258c0a612f9895e704740e510cc2c9d3258c0c4e3ece75e704740f0b215ea9f3258c00bbec4b35f704740
  bbox:
  - -96.7912818
  - 46.8775716
  - -96.7904308
  - 46.8779958
publishable: false
---

# 100011895 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1929 English Gothic Revival church (substitutes): Faribault gray sandstone, slate steep gable roof, cruciform plan, corner tower with pointed-arch stained glass, round window, louvered belfry, small cupola, crenellated parapets; NPS not digitized.

Chosen GERS `968b74aa-51cd-4c11-8d5e-449a42ace3dc` v2, area 1820.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: NPS not digitized (church/SHPO/guide substitutes); footprint includes 2002 west addition. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.79083259333333, 46.87783318), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 22.0m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.6: "Louvered belfry, cupola, crenellated parapets and round window absent; corner tower is a plain block." Stage-5 fix in `sculpt.py` `refine()`: louvered belfry panels with slats, enlarged round tower window, and crenellated merlons on tower top and nave eaves (cupola already present, retained). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
