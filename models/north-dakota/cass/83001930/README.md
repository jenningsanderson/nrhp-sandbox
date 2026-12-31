---
nrhp_ref: '83001930'
name: Knerr Block, Floyd Block, McHench Building and Webster and Cole Building
state: north-dakota
county: Cass
city: Fargo
address: 13, 15, 17-19, and 21-23 8th St., S.
gers_id: 0c364cd6-393d-4bab-85c0-ed41d1f1fed4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Knerr cornice/storefronts
  improved; other three complex buildings still unmodelled, openings sparse.
lon: -96.79148364
lat: 46.874012640000004
eave_height_m: 8.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001930
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Knerr cornice/storefronts
    improved; other three complex buildings still unmodelled, openings sparse.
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
  lon: -96.79148364
  lat: 46.874012640000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ed2d4036a43258c088862062de6f4740a01dcb16a43258c04c7ca477e06f474050f5752aaa3258c093567c43e16f47405023884eaa3258c01d2c5217df6f4740eb01f390a93258c07c348b06df6f4740ed2d4036a43258c088862062de6f4740
  bbox:
  - -96.7916447
  - 46.8739741
  - -96.7912652
  - 46.874062
publishable: false
---

# 83001930 — Knerr Block, Floyd Block, McHench Building and Webster and Cole Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Knerr/Floyd/McHench/Webster-Coe: 2-story red pressed-brick commercial blocks, stone trim, storefronts with apartments above, arched central entry, jack-arched windows, high-relief corbelled brick cornice, plain parapet/name block; photo viewed. Knerr principal modelled.

Chosen GERS `0c364cd6-393d-4bab-85c0-ed41d1f1fed4` v1, area 204.1m2, sources ['OpenStreetMap'].
Identity: held: 4-building complex, principal F.O. Knerr named footprint only; Floyd/McHench/Webster-Coe flagged not modelled, east-side candidates rejected. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.79148364, 46.874012640000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 9.2m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.6: "Only principal Knerr block modelled; corbelled cornice, storefronts and other three buildings absent." Stage-5 fix in `sculpt.py` `refine()`: stacked corbelled cornice with brackets, four storefront bays with division piers, sign band and parapet name block; the other three complex buildings remain unmodelled (footprint is Knerr only, flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
